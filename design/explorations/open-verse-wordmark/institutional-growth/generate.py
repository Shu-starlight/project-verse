#!/usr/bin/env python3
"""Generate OVW-F01-06 institutional-growth proofs.

This phase cultivates the existing Final-E Next Arm lead. It does not create a
new candidate, a symbol, a monogram, or a direct RE:VERSE construction. The
outputs test whether the same wordmark can move from luxury-fashion category
codes toward a dependable institutional signature.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MASTER_DIR = ROOT / "master"
PREVIOUS_MASTER = ROOT.parent / "inevitable-refinement" / "master" / "OVW-F01-06-positive.svg"

SVG_NS = "http://www.w3.org/2000/svg"
CANDIDATE_ID = "OVW-F01-06"
MIDNIGHT = "#070A12"
WHITE = "#FFFFFF"
PAPER = "#F2F4F7"
PANEL = "#E5E9EF"
MUTED = "#566173"
LINE = "#C8D0DA"
PASS = "#166534"
WARN = "#92400E"
FAIL = "#991B1B"

# Tight master bounds. Clear space is a usage rule, not transparent canvas.
ARTBOARD_WIDTH = 677.0
ARTBOARD_HEIGHT = 166.0
VISIBLE_INK_X = 1.0
VISIBLE_INK_WIDTH = 675.0
CAP_TOP = 3.0
BASELINE = 163.0
CAP_HEIGHT = 160.0
CLEAR_SPACE = 80.0  # 0.5H; compact exception remains 0.25H.

GLYPH_WIDTHS = (120.0, 110.0, 124.0, 118.0, 110.0)
PAIR_GAPS = (20.0, 23.0, 19.0, 21.0)
E_TOP_ARM = 108.0
E_MIDDLE_ARM = 82.0
E_BOTTOM_ARM = 110.0
FINAL_E_ARM = 120.0
FINAL_E_EXTENSION = FINAL_E_ARM - E_BOTTOM_ARM
V_MICRO_FLAT = 4.0

PREVIOUS_VISIBLE_X = 1.0
PREVIOUS_VISIBLE_WIDTH = 707.0
PREVIOUS_CAP_TOP = 3.0

S_SEGMENTS = (
    ((101.5, 25.0), (92.5, 5.0), (29.0, 5.0), (19.0, 44.5)),
    ((19.0, 44.5), (11.5, 74.125), (32.5, 78.5), (59.0, 86.0)),
    ((59.0, 86.0), (92.125, 95.375), (112.5, 104.5), (103.5, 128.0)),
    ((103.5, 128.0), (93.6, 153.85), (28.0, 156.5), (17.0, 132.0)),
)
R_BOWL_SEGMENTS = (
    ((73.0, 15.75), (86.0, 15.75), (94.0, 27.5), (94.0, 46.875)),
    ((94.0, 46.875), (94.0, 66.25), (86.0, 78.0), (73.0, 78.0)),
)
BRAND_CONTEXTS = ("Reliability report", "System status", "Technical note", "Control surface")
INDUSTRIAL_CONTEXTS = ("Equipment plate", "Material scale", "Facility signage", "Document spine")

PLATE_SURFACE = "#B9C0C8"
PLATE_INK = "#3D4650"
SPINE_X = 996.0
SPINE_Y = 818.0
SPINE_WIDTH = 74.0
SPINE_HEIGHT = 354.0
SPINE_MARK_VISIBLE_WIDTH = 176.0
SPINE_MARK_SCALE = SPINE_MARK_VISIBLE_WIDTH / VISIBLE_INK_WIDTH
# The rotated artboard is centered inside the physical spine, not merely placed
# by its baseline. This keeps every reversed glyph on the dark substrate.
SPINE_MARK_X = SPINE_X + (SPINE_WIDTH - ARTBOARD_HEIGHT * SPINE_MARK_SCALE) / 2
SPINE_MARK_Y = SPINE_Y + (SPINE_HEIGHT + SPINE_MARK_VISIBLE_WIDTH) / 2


@dataclass(frozen=True)
class OpticalMetrics:
    polarity: str
    v_diagonal: float
    e_vertical: float
    e_horizontal: float
    r_bowl: float
    r_leg: float
    s_curve: float
    edge_inset: float


POSITIVE = OpticalMetrics(
    polarity="positive",
    v_diagonal=27.0,
    e_vertical=26.0,
    e_horizontal=24.0,
    r_bowl=25.5,
    r_leg=26.0,
    s_curve=25.5,
    edge_inset=0.0,
)

REVERSED = OpticalMetrics(
    polarity="reversed",
    v_diagonal=26.1,
    e_vertical=25.1,
    e_horizontal=23.1,
    r_bowl=24.6,
    r_leg=25.1,
    s_curve=24.6,
    edge_inset=0.45,
)

POLARITIES = {metrics.polarity: metrics for metrics in (POSITIVE, REVERSED)}


def number(value: float, precision: int = 3) -> str:
    if abs(value - round(value)) < 1e-7:
        return str(int(round(value)))
    return f"{value:.{precision}f}".rstrip("0").rstrip(".")


def rect(x: float, y: float, width: float, height: float, *, fill: str = "currentColor") -> str:
    return (
        f'<rect x="{number(x)}" y="{number(y)}" width="{number(width)}" '
        f'height="{number(height)}" fill="{fill}"/>'
    )


def cubic_value(p0: float, p1: float, p2: float, p3: float, t: float) -> float:
    inverse = 1.0 - t
    return (
        inverse**3 * p0
        + 3 * inverse * inverse * t * p1
        + 3 * inverse * t * t * p2
        + t**3 * p3
    )


def cubic_extrema_parameters(p0: float, p1: float, p2: float, p3: float) -> tuple[float, ...]:
    a = -p0 + 3 * p1 - 3 * p2 + p3
    b = 2 * (p0 - 2 * p1 + p2)
    c = p1 - p0
    if abs(a) < 1e-12:
        if abs(b) < 1e-12:
            return ()
        root = -c / b
        return (root,) if 0 < root < 1 else ()
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return ()
    square_root = math.sqrt(discriminant)
    roots = ((-b + square_root) / (2 * a), (-b - square_root) / (2 * a))
    return tuple(root for root in roots if 0 < root < 1)


def s_conservative_ink_bounds(metrics: OpticalMetrics) -> tuple[float, float, float, float]:
    axes: list[list[float]] = [[], []]
    for segment in S_SEGMENTS:
        for axis in (0, 1):
            values = tuple(point[axis] for point in segment)
            parameters = (0.0, 1.0, *cubic_extrema_parameters(*values))
            axes[axis].extend(cubic_value(*values, parameter) for parameter in parameters)
    radius = metrics.s_curve / 2
    return (
        min(axes[0]) - radius,
        CAP_TOP + min(axes[1]) - radius,
        max(axes[0]) + radius,
        CAP_TOP + max(axes[1]) + radius,
    )


def origins() -> tuple[float, ...]:
    positions = [VISIBLE_INK_X]
    for index in range(4):
        positions.append(positions[-1] + GLYPH_WIDTHS[index] + PAIR_GAPS[index])
    return tuple(positions)


ORIGINS = origins()


def glyph_v(x: float, metrics: OpticalMetrics) -> str:
    inset = metrics.edge_inset
    outer_left = x + inset
    outer_right = x + GLYPH_WIDTHS[0] - inset
    inner_left = x + metrics.v_diagonal
    inner_right = x + GLYPH_WIDTHS[0] - metrics.v_diagonal
    inner_apex_x = x + 61.0
    inner_apex_y = 128.0 + inset
    outer_apex_y = 164.0 - inset
    flat_left = x + 59.0 + inset * 0.5
    flat_right = x + 63.0 - inset * 0.5
    d = (
        f"M {number(outer_left)} {number(CAP_TOP + inset)} "
        f"L {number(inner_left)} {number(CAP_TOP + inset)} "
        f"L {number(inner_apex_x)} {number(inner_apex_y)} "
        f"L {number(inner_right)} {number(CAP_TOP + inset)} "
        f"L {number(outer_right)} {number(CAP_TOP + inset)} "
        f"L {number(flat_right)} {number(outer_apex_y)} "
        f"L {number(flat_left)} {number(outer_apex_y)} Z"
    )
    return f'<path d="{d}" fill="currentColor" fill-rule="nonzero"/>'


def glyph_e(x: float, metrics: OpticalMetrics, *, final: bool) -> list[str]:
    inset = metrics.edge_inset
    horizontal = metrics.e_horizontal
    top_y = 15.0 - horizontal / 2
    middle_y = 82.0 - horizontal / 2
    bottom_y = 151.0 - horizontal / 2
    middle_length = FINAL_E_ARM if final else E_MIDDLE_ARM

    def arm(y: float, length: float) -> str:
        # Both ends retract in the reversed master. The old proof only inset the
        # left edge, leaving the exposed white terminal optically uncorrected.
        return rect(x + inset, y, length - 2 * inset, horizontal)

    return [
        rect(x + inset, CAP_TOP + inset, metrics.e_vertical, CAP_HEIGHT - 2 * inset),
        arm(top_y, E_TOP_ARM),
        arm(middle_y, middle_length),
        arm(bottom_y, E_BOTTOM_ARM),
    ]


def glyph_r(x: float, metrics: OpticalMetrics) -> list[str]:
    inset = metrics.edge_inset
    bowl_start = R_BOWL_SEGMENTS[0][0]
    bowl_commands = [f"M {number(x + 13.0)} {number(bowl_start[1])} H {number(x + bowl_start[0])}"]
    for _segment_start, control_1, control_2, end in R_BOWL_SEGMENTS:
        bowl_commands.append(
            f"C {number(x + control_1[0])} {number(control_1[1])} "
            f"{number(x + control_2[0])} {number(control_2[1])} "
            f"{number(x + end[0])} {number(end[1])}"
        )
    bowl_commands.append(f"H {number(x + 13.0)}")
    bowl_d = " ".join(bowl_commands)
    leg_inset = (26.0 - metrics.r_leg) / 2
    leg_d = (
        f"M {number(x + 54.0 + leg_inset)} 82 "
        f"C {number(x + 62.0 + leg_inset)} 82 {number(x + 70.0 - leg_inset)} 85 "
        f"{number(x + 76.0 - leg_inset)} 93 "
        f"L {number(x + 122.0 - leg_inset)} {number(BASELINE - inset)} "
        f"L {number(x + 96.0 + leg_inset)} {number(BASELINE - inset)} "
        f"L {number(x + 58.0 + leg_inset)} 101 "
        f"C {number(x + 55.0 + leg_inset)} 96 {number(x + 53.0 + leg_inset)} 89 "
        f"{number(x + 54.0 + leg_inset)} 82 Z"
    )
    return [
        rect(x + inset, CAP_TOP + inset, metrics.e_vertical, CAP_HEIGHT - 2 * inset),
        (
            f'<path d="{bowl_d}" fill="none" stroke="currentColor" '
            f'stroke-width="{number(metrics.r_bowl)}" stroke-linecap="butt" stroke-linejoin="round"/>'
        ),
        f'<path d="{leg_d}" fill="currentColor"/>',
    ]


def glyph_s(x: float, metrics: OpticalMetrics) -> str:
    start = S_SEGMENTS[0][0]
    commands = [f"M {number(x + start[0])} {number(CAP_TOP + start[1])}"]
    for _segment_start, control_1, control_2, end in S_SEGMENTS:
        commands.append(
            f"C {number(x + control_1[0])} {number(CAP_TOP + control_1[1])} "
            f"{number(x + control_2[0])} {number(CAP_TOP + control_2[1])} "
            f"{number(x + end[0])} {number(CAP_TOP + end[1])}"
        )
    d = " ".join(commands)
    return (
        f'<path d="{d}" fill="none" stroke="currentColor" '
        f'stroke-width="{number(metrics.s_curve)}" stroke-linecap="butt" stroke-linejoin="round"/>'
    )


def render_geometry(metrics: OpticalMetrics) -> str:
    shapes: list[str] = [glyph_v(ORIGINS[0], metrics)]
    shapes.extend(glyph_e(ORIGINS[1], metrics, final=False))
    shapes.extend(glyph_r(ORIGINS[2], metrics))
    shapes.append(glyph_s(ORIGINS[3], metrics))
    shapes.extend(glyph_e(ORIGINS[4], metrics, final=True))
    return "\n    ".join(shapes)


def shape_hash(metrics: OpticalMetrics) -> str:
    return hashlib.sha256(render_geometry(metrics).encode("utf-8")).hexdigest()


def master_svg(metrics: OpticalMetrics) -> str:
    default_color = WHITE if metrics.polarity == "reversed" else MIDNIGHT
    metadata = {
        "candidateId": CANDIDATE_ID,
        "kind": f"institutional growth {metrics.polarity} optical master",
        "status": "Exploratory growth proof — not approved",
        "source": "../../inevitable-refinement/master/OVW-F01-06-positive.svg",
        "polarity": metrics.polarity,
        "metrics": asdict(metrics),
        "glyphWidths": GLYPH_WIDTHS,
        "pairGaps": PAIR_GAPS,
        "finalEArm": FINAL_E_ARM,
        "finalEExtension": FINAL_E_EXTENSION,
        "visibleInkWidth": VISIBLE_INK_WIDTH,
        "clearSpaceMinimum": CLEAR_SPACE,
        "shapeHash": shape_hash(metrics),
        "newCandidateAdded": False,
        "standaloneSymbolAdded": False,
        "directFutureBrandEncodingAdded": False,
        "artwork": "custom SVG geometry; no font dependency",
    }
    metadata_json = html.escape(json.dumps(metadata, ensure_ascii=False, sort_keys=True))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {number(ARTBOARD_WIDTH)} {number(ARTBOARD_HEIGHT)}" role="img"
  aria-labelledby="{CANDIDATE_ID}-{metrics.polarity}-growth-title {CANDIDATE_ID}-{metrics.polarity}-growth-desc"
  data-candidate-id="{CANDIDATE_ID}" data-polarity="{metrics.polarity}"
  data-shape-hash="{shape_hash(metrics)}" style="color:var(--verse-mark-color, {default_color})">
  <title id="{CANDIDATE_ID}-{metrics.polarity}-growth-title">Exploratory {CANDIDATE_ID} institutional-growth {metrics.polarity} wordmark</title>
  <desc id="{CANDIDATE_ID}-{metrics.polarity}-growth-desc">Not approved. The existing OVW-F01-06 wordmark cultivated as a trusted institutional signature; no new candidate, symbol, monogram, or direct future-brand construction.</desc>
  <metadata>{metadata_json}</metadata>
  <g id="{CANDIDATE_ID}-institutional-growth-{metrics.polarity}" aria-label="VERSE" color="currentColor">
    {render_geometry(metrics)}
  </g>
</svg>
'''


def svg_document(title: str, desc: str, width: int, height: int, body: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {width} {height}" width="{width}" height="{height}"
  role="img" aria-labelledby="document-title document-desc">
  <title id="document-title">{html.escape(title)}</title>
  <desc id="document-desc">{html.escape(desc)}</desc>
{body}
</svg>
'''


def mark_group(
    x: float,
    y: float,
    visible_width: float,
    color: str,
    *,
    polarity: str = "positive",
    opacity: float = 1.0,
) -> str:
    metrics = POLARITIES[polarity]
    scale = visible_width / VISIBLE_INK_WIDTH
    translate_x = x - VISIBLE_INK_X * scale
    return (
        f'<g transform="translate({number(translate_x, 9)} {number(y)}) scale({number(scale, 12)})" '
        f'data-visible-width="{number(visible_width, 6)}" color="{color}" opacity="{number(opacity)}">\n'
        f'    {render_geometry(metrics)}\n'
        "  </g>"
    )


def mark_group_by_cap(
    x: float,
    y: float,
    cap_height: float,
    color: str,
    *,
    polarity: str = "positive",
) -> str:
    return mark_group(x, y, cap_height * VISIBLE_INK_WIDTH / CAP_HEIGHT, color, polarity=polarity)


def previous_geometry() -> str:
    source = PREVIOUS_MASTER.read_text(encoding="utf-8")
    match = re.search(
        r'<g id="OVW-F01-06-refined-positive-wordmark"[^>]*>\s*(.*?)\s*</g>',
        source,
        flags=re.DOTALL,
    )
    if match is None:
        raise ValueError(f"cannot locate previous master geometry: {PREVIOUS_MASTER}")
    return match.group(1)


def previous_group_by_cap(x: float, y: float, cap_height: float, color: str) -> str:
    scale = cap_height / CAP_HEIGHT
    translate_x = x - PREVIOUS_VISIBLE_X * scale
    return (
        f'<g transform="translate({number(translate_x)} {number(y)}) scale({number(scale)})" '
        f'color="{color}">\n    {previous_geometry()}\n  </g>'
    )


def banner(width: int, text: str) -> str:
    return f'''  <rect x="48" y="104" width="{width - 96}" height="38" rx="4" fill="#DDE3EA"/>
  <text x="66" y="129" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700" letter-spacing="0.35">{html.escape(text)}</text>'''


def verdict(text: str, x: float, y: float, color: str) -> str:
    return f'<text x="{number(x)}" y="{number(y)}" fill="{color}" font-family="Arial, sans-serif" font-size="11" font-weight="700">{html.escape(text)}</text>'


def render_geometry_comparison() -> str:
    width, height = 1800, 1220
    cap = 145.0
    previous_width = cap * PREVIOUS_VISIBLE_WIDTH / CAP_HEIGHT
    current_width = cap * VISIBLE_INK_WIDTH / CAP_HEIGHT
    construction_cap = 250.0
    construction_width = construction_cap * VISIBLE_INK_WIDTH / CAP_HEIGHT
    construction_x = 148.0
    construction_y = 660.0
    scale = construction_cap / CAP_HEIGHT
    gap_labels: list[str] = []
    for index in range(4):
        center = ORIGINS[index] + GLYPH_WIDTHS[index] + PAIR_GAPS[index] / 2
        x = construction_x + (center - VISIBLE_INK_X) * scale
        gap_labels.extend(
            [
                f'<line x1="{number(x)}" y1="1008" x2="{number(x)}" y2="1034" stroke="{MUTED}"/>',
                f'<text x="{number(x)}" y="1055" fill="{MUTED}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700">{number(PAIR_GAPS[index])}</text>',
            ]
        )

    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">OVW-F01-06 · INSTITUTIONAL GROWTH</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Same candidate and continuation grammar. Less display tension; more operational density.</text>
{banner(width, "EXPLORATORY GROWTH PROOF · NOT AN APPROVED VERSE LOGO · NO NEW CANDIDATE")}
  <rect x="48" y="176" width="824" height="370" rx="10" fill="{WHITE}" stroke="{LINE}"/>
  <text x="78" y="214" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13" font-weight="700">BEFORE · INEVITABLE REFINEMENT · SAME 145U CAP HEIGHT</text>
  {previous_group_by_cap(104, 274, cap, MIDNIGHT)}
  <text x="78" y="470" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">707u wide · 4.419H · gaps 93u · E 24/22u</text>
  <text x="78" y="498" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">2u V point · R kick to 126u · 14u final-E protrusion</text>
  <rect x="900" y="176" width="852" height="370" rx="10" fill="{MIDNIGHT}"/>
  <text x="930" y="214" fill="{WHITE}" opacity="0.68" font-family="Arial, sans-serif" font-size="13" font-weight="700">GROWTH · TRUSTED SIGNATURE · SAME 145U CAP HEIGHT</text>
  {mark_group_by_cap(956, 274, cap, WHITE, polarity="reversed")}
  <text x="930" y="470" fill="{WHITE}" font-family="Arial, sans-serif" font-size="14" font-weight="700">675u wide · 4.219H · gaps 83u · E 26/24u</text>
  <text x="930" y="498" fill="{WHITE}" opacity="0.66" font-family="Arial, sans-serif" font-size="13">4u V base · load-bearing R leg · 10u final-E protrusion</text>
  <rect x="48" y="580" width="1704" height="586" rx="10" fill="{WHITE}" stroke="{LINE}"/>
  <text x="78" y="620" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="17" font-weight="700">CONSTRUCTION · ONE HORIZONTAL DATUM, ONE MEANINGFUL EXCEPTION</text>
  <line x1="{construction_x}" y1="{number(construction_y + CAP_TOP * scale)}" x2="{number(construction_x + construction_width)}" y2="{number(construction_y + CAP_TOP * scale)}" stroke="#9BA6B4" stroke-dasharray="5 5"/>
  <line x1="{construction_x}" y1="{number(construction_y + 70 * scale)}" x2="{number(construction_x + construction_width)}" y2="{number(construction_y + 70 * scale)}" stroke="#B8C0CB" stroke-dasharray="4 6"/>
  <line x1="{construction_x}" y1="{number(construction_y + 94 * scale)}" x2="{number(construction_x + construction_width)}" y2="{number(construction_y + 94 * scale)}" stroke="#B8C0CB" stroke-dasharray="4 6"/>
  <line x1="{construction_x}" y1="{number(construction_y + BASELINE * scale)}" x2="{number(construction_x + construction_width)}" y2="{number(construction_y + BASELINE * scale)}" stroke="#9BA6B4" stroke-dasharray="5 5"/>
  {mark_group_by_cap(construction_x, construction_y, construction_cap, MIDNIGHT)}
  {''.join(gap_labels)}
  <text x="78" y="1102" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">System</text>
  <text x="142" y="1102" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">widths 120 / 110 / 124 / 118 / 110 · gaps 20 / 23 / 19 / 21 · clear space 0.5H</text>
  <text x="78" y="1134" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Final E</text>
  <text x="142" y="1134" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">middle arm 120 = opening V width 120; extension 10 = minimum quiet continuation at 96px</text>'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} institutional growth comparison",
        "Not approved. Same-cap-height comparison between the preserved OVW-F01-06 refinement and its institutional-growth proof; no new logo candidate or symbol.",
        width,
        height,
        body,
    )


def render_size_sheet() -> str:
    width = 1800
    sizes = (16, 24, 32, 48, 64, 96, 128, 256)
    row_height = 180
    height = 174 + len(sizes) * row_height + 40
    rows: list[str] = []
    for index, size in enumerate(sizes):
        y = 166 + index * row_height
        cap = size * CAP_HEIGHT / VISIBLE_INK_WIDTH
        stroke = size * POSITIVE.e_vertical / VISIBLE_INK_WIDTH
        extension = size * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH
        if size >= 96:
            status, color = "PREFERRED", PASS
        elif size == 64:
            status, color = "CONTROLLED EXCEPTION", WARN
        elif size == 48:
            status, color = "DEGRADED", WARN
        else:
            status, color = "IDENTITY FAIL", FAIL
        rows.append(
            f'''  <g id="size-{size}">
    <text x="48" y="{y + 42}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{size}px</text>
    <text x="48" y="{y + 68}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11">cap {number(cap)} · stem {number(stroke)} · E +{number(extension)}</text>
    <text x="48" y="{y + 96}" fill="{color}" font-family="Arial, sans-serif" font-size="11" font-weight="700">{status}</text>
    <rect x="230" y="{y}" width="730" height="150" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <rect x="990" y="{y}" width="730" height="150" rx="8" fill="{MIDNIGHT}"/>
    <text x="250" y="{y + 24}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11" font-weight="700">POSITIVE · ACTUAL VISIBLE WIDTH</text>
    <text x="1010" y="{y + 24}" fill="{WHITE}" opacity="0.62" font-family="Arial, sans-serif" font-size="11" font-weight="700">REVERSED · TERMINALS RETRACTED 0.45U</text>
    {mark_group(260, y + 52, size, MIDNIGHT)}
    {mark_group(1020, y + 52, size, WHITE, polarity="reversed")}
  </g>'''
        )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">INSTITUTIONAL-GROWTH SIZE PROOF</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Weight and density improve operational reading. The horizontal wordmark still refuses square-format misuse.</text>
{banner(width, "SAME OVW-F01-06 · 96PX PREFERRED · 64PX EXCEPTION · 16–32PX FORMAT FAILURE")}
{chr(10).join(rows)}'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} institutional-growth size proof",
        "Not approved. The same OVW-F01-06 institutional-growth wordmark is preferred at 96 pixels and above, a controlled exception at 64 pixels, degraded at 48 pixels, and a format failure at 16 to 32 pixels; positive and reversed optical masters are shown through 256 pixels.",
        width,
        height,
        body,
    )


def render_brand_air_sheet() -> str:
    width, height = 1800, 1390
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">BRAND AIR · IDENTIFIER, NOT HERO</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">The signature supports accountable information. Document title, revision, date, owner, and status remain primary.</text>
{banner(width, "SIMULATED BRAND APPLICATIONS · EXPLORATORY · NO PRODUCT, UPTIME, OR OPERATIONAL CLAIM")}

  <g id="brand-reliability-report">
    <rect x="48" y="176" width="824" height="540" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="78" y="212" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Reliability report</text>
    <rect x="78" y="238" width="764" height="438" fill="#FAFBFC" stroke="{LINE}"/>
    {mark_group(112, 272, 154, MIDNIGHT)}
    <text x="112" y="382" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="29" font-weight="700">Reliability review</text>
    <text x="112" y="414" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">Sample document · No operational claim</text>
    <line x1="112" y1="450" x2="808" y2="450" stroke="{LINE}"/>
    <text x="112" y="486" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">REVISION</text>
    <text x="286" y="486" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13">Draft 0.1</text>
    <text x="112" y="522" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">ISSUED</text>
    <text x="286" y="522" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13">2026-07-13</text>
    <text x="112" y="558" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">STATUS</text>
    <text x="286" y="558" fill="{WARN}" font-family="Arial, sans-serif" font-size="13" font-weight="700">EXPLORATORY</text>
    <text x="112" y="620" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">Signature fixed to the information grid; no centered fashion-cover treatment.</text>
  </g>

  <g id="brand-system-status">
    <rect x="928" y="176" width="824" height="540" rx="8" fill="{MIDNIGHT}"/>
    <text x="958" y="212" fill="{WHITE}" font-family="Arial, sans-serif" font-size="14" font-weight="700">System status</text>
    <rect x="958" y="238" width="764" height="438" fill="#111722" stroke="#303948"/>
    {mark_group(992, 270, 138, WHITE, polarity="reversed")}
    <text x="992" y="370" fill="{WHITE}" font-family="Arial, sans-serif" font-size="26" font-weight="700">Example system state</text>
    <text x="992" y="401" fill="{WHITE}" opacity="0.62" font-family="Arial, sans-serif" font-size="13">Simulated surface · Not a live service</text>
    <line x1="992" y1="438" x2="1688" y2="438" stroke="#394353"/>
    <circle cx="1000" cy="478" r="6" fill="#7FA68A"/>
    <text x="1020" y="483" fill="{WHITE}" font-family="Arial, sans-serif" font-size="13">Sample component A</text>
    <text x="1648" y="483" fill="{WHITE}" opacity="0.56" text-anchor="end" font-family="Arial, sans-serif" font-size="12">EXAMPLE</text>
    <line x1="992" y1="512" x2="1688" y2="512" stroke="#2D3542"/>
    <circle cx="1000" cy="550" r="6" fill="#7FA68A"/>
    <text x="1020" y="555" fill="{WHITE}" font-family="Arial, sans-serif" font-size="13">Sample component B</text>
    <text x="1648" y="555" fill="{WHITE}" opacity="0.56" text-anchor="end" font-family="Arial, sans-serif" font-size="12">EXAMPLE</text>
    <text x="992" y="624" fill="{WHITE}" opacity="0.58" font-family="Arial, sans-serif" font-size="12">The brand signs the state; it does not replace evidence about the state.</text>
  </g>

  <g id="brand-technical-note">
    <rect x="48" y="752" width="824" height="540" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="78" y="788" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Technical note</text>
    <rect x="78" y="814" width="764" height="438" fill="{WHITE}" stroke="{LINE}"/>
    <rect x="78" y="814" width="12" height="438" fill="{MIDNIGHT}"/>
    {mark_group(118, 848, 148, MIDNIGHT)}
    <text x="118" y="950" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">TECHNICAL NOTE · DRAFT 001</text>
    <text x="118" y="995" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="27" font-weight="700">A traceable decision record</text>
    <text x="118" y="1027" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">Sample composition for a document that must remain legible and attributable.</text>
    <line x1="118" y1="1070" x2="808" y2="1070" stroke="{LINE}"/>
    <text x="118" y="1110" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">Owner</text>
    <text x="286" y="1110" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">Sample owner</text>
    <text x="118" y="1146" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">Review state</text>
    <text x="286" y="1146" fill="{WARN}" font-family="Arial, sans-serif" font-size="13">Exploratory</text>
    <text x="118" y="1182" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">Next review</text>
    <text x="286" y="1182" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">Not scheduled</text>
  </g>

  <g id="brand-control-surface">
    <rect x="928" y="752" width="824" height="540" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="958" y="788" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Control surface</text>
    <rect x="958" y="814" width="764" height="438" fill="#F8FAFC" stroke="{LINE}"/>
    <rect x="958" y="814" width="764" height="74" fill="{WHITE}" stroke="{LINE}"/>
    {mark_group(988, 838, 126, MIDNIGHT)}
    <text x="1678" y="856" fill="{MUTED}" text-anchor="end" font-family="Arial, sans-serif" font-size="12">SAMPLE ENVIRONMENT</text>
    <text x="990" y="940" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">Review queue</text>
    <text x="990" y="970" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">No live data. Layout proof only.</text>
    <rect x="990" y="1010" width="700" height="58" rx="4" fill="{WHITE}" stroke="{LINE}"/>
    <text x="1012" y="1045" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13">Sample item 001</text>
    <text x="1668" y="1045" fill="{WARN}" text-anchor="end" font-family="Arial, sans-serif" font-size="12" font-weight="700">REVIEW</text>
    <rect x="990" y="1086" width="700" height="58" rx="4" fill="{WHITE}" stroke="{LINE}"/>
    <text x="1012" y="1121" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13">Sample item 002</text>
    <text x="1668" y="1121" fill="{MUTED}" text-anchor="end" font-family="Arial, sans-serif" font-size="12" font-weight="700">DRAFT</text>
    <text x="990" y="1200" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">Compact, left-anchored use tests the wordmark as infrastructure UI identity.</text>
  </g>
  <text x="48" y="1352" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">Category gate: no editorial tracking, no oversized centered mark, no invented proof, no decorative luxury cues.</text>'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} institutional brand-air proof",
        "Not approved. Simulated reliability report, system-status, technical-note, and control-surface applications use the same OVW-F01-06 as a compact identifier rather than a fashion-style hero mark.",
        width,
        height,
        body,
    )


def render_industrial_sheet() -> str:
    width, height = 1800, 1390
    stroke_25 = 25 * POSITIVE.e_vertical / VISIBLE_INK_WIDTH
    stroke_35 = 35 * POSITIVE.e_vertical / VISIBLE_INK_WIDTH
    stroke_50 = 50 * POSITIVE.e_vertical / VISIBLE_INK_WIDTH
    flat_35 = 35 * V_MICRO_FLAT / VISIBLE_INK_WIDTH
    extension_35 = 35 * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">INDUSTRIAL EXECUTION · GEOMETRY BEFORE MATERIAL</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Controlled SVG scenes test hierarchy and scale. They are not evidence from machining, print, thread, or installation.</text>
{banner(width, "SIMULATED INDUSTRIAL PROOFS · REAL MATERIAL SAMPLES REMAIN REQUIRED")}

  <g id="industrial-equipment-plate">
    <rect x="48" y="176" width="824" height="520" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="78" y="212" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Equipment plate</text>
    <rect x="104" y="258" width="712" height="348" rx="12" fill="{PLATE_SURFACE}" stroke="#8C959F"/>
    <circle cx="136" cy="290" r="8" fill="#7B848E"/><circle cx="784" cy="290" r="8" fill="#7B848E"/>
    <circle cx="136" cy="574" r="8" fill="#7B848E"/><circle cx="784" cy="574" r="8" fill="#7B848E"/>
    {mark_group(174, 326, 300, PLATE_INK)}
    <line x1="174" y1="430" x2="746" y2="430" stroke="#8B949E"/>
    <text x="174" y="468" fill="{PLATE_INK}" font-family="Arial, sans-serif" font-size="12" font-weight="700">SAMPLE PLATE · NOT A PRODUCT</text>
    <text x="174" y="500" fill="{PLATE_INK}" font-family="Arial, sans-serif" font-size="12">MODEL: —　REV: DRAFT　SERIAL: —</text>
    <text x="174" y="532" fill="{PLATE_INK}" font-family="Arial, sans-serif" font-size="12">MATERIAL AND PROCESS: UNVERIFIED</text>
    {verdict("35MM MATERIAL GATE · UNVERIFIED", 174, 572, WARN)}
  </g>

  <g id="industrial-material-scale">
    <rect x="928" y="176" width="824" height="520" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="958" y="212" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Material scale</text>
    <text x="972" y="276" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">VISIBLE WIDTH</text>
    <text x="1190" y="276" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">VERTICAL</text>
    <text x="1392" y="276" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">V BASE</text>
    <text x="1562" y="276" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">E EXT.</text>
    <line x1="972" y1="298" x2="1692" y2="298" stroke="{LINE}"/>
    <text x="972" y="342" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15">25 mm</text>
    <text x="1190" y="342" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(stroke_25)} mm</text>
    <text x="1392" y="342" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(25 * V_MICRO_FLAT / VISIBLE_INK_WIDTH)} mm</text>
    <text x="1562" y="342" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(25 * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH)} mm</text>
    <line x1="972" y1="372" x2="1692" y2="372" stroke="{LINE}"/>
    <text x="972" y="416" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15" font-weight="700">35 mm gate</text>
    <text x="1190" y="416" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15">{number(stroke_35)} mm</text>
    <text x="1392" y="416" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15">{number(flat_35)} mm</text>
    <text x="1562" y="416" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15">{number(extension_35)} mm</text>
    <line x1="972" y1="446" x2="1692" y2="446" stroke="{LINE}"/>
    <text x="972" y="490" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15">50 mm</text>
    <text x="1190" y="490" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(stroke_50)} mm</text>
    <text x="1392" y="490" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(50 * V_MICRO_FLAT / VISIBLE_INK_WIDTH)} mm</text>
    <text x="1562" y="490" fill="{MUTED}" font-family="Arial, sans-serif" font-size="15">{number(50 * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH)} mm</text>
    <line x1="972" y1="520" x2="1692" y2="520" stroke="{LINE}"/>
    <text x="972" y="566" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">Calculated geometry only. Kerf, ink gain, thread pull, substrate, viewing distance, and coating remain unknown.</text>
    {verdict("NO MATERIAL PASS CLAIM", 972, 614, WARN)}
  </g>

  <g id="industrial-facility-signage">
    <rect x="48" y="732" width="824" height="520" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="78" y="768" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Facility signage</text>
    <rect x="90" y="806" width="740" height="344" fill="#D9DDE2"/>
    <rect x="144" y="862" width="632" height="232" fill="#F7F7F5" stroke="#B7BEC7"/>
    {mark_group(186, 914, 360, MIDNIGHT)}
    <text x="186" y="1048" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">SIMULATED SIGN · DISTANCE / LIGHT / FABRICATION UNVERIFIED</text>
    {verdict("VECTOR PASS CANDIDATE · PHYSICAL TEST REQUIRED", 186, 1082, WARN)}
  </g>

  <g id="industrial-document-spine">
    <rect x="928" y="732" width="824" height="520" rx="8" fill="{WHITE}" stroke="{LINE}"/>
    <text x="958" y="768" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Document spine</text>
    <rect x="{number(SPINE_X)}" y="{number(SPINE_Y)}" width="688" height="{number(SPINE_HEIGHT)}" fill="#ECEFF2" stroke="#BBC3CC"/>
    <rect x="{number(SPINE_X)}" y="{number(SPINE_Y)}" width="{number(SPINE_WIDTH)}" height="{number(SPINE_HEIGHT)}" fill="{MIDNIGHT}"/>
    <g transform="translate({number(SPINE_MARK_X, 6)} {number(SPINE_MARK_Y, 6)}) rotate(-90)">{mark_group(0, 0, SPINE_MARK_VISIBLE_WIDTH, WHITE, polarity="reversed")}</g>
    <text x="1110" y="882" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">SAMPLE OPERATIONS MANUAL</text>
    <text x="1110" y="930" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="26" font-weight="700">Reference volume</text>
    <text x="1110" y="966" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">Draft composition · Not an issued manual</text>
    <line x1="1110" y1="1010" x2="1646" y2="1010" stroke="{LINE}"/>
    <text x="1110" y="1050" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13">REV 0.1</text>
    <text x="1646" y="1050" fill="{MUTED}" text-anchor="end" font-family="Arial, sans-serif" font-size="13">EXPLORATORY</text>
    <text x="1110" y="1118" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">Identity remains legible when subordinate to archival information.</text>
  </g>
  <text x="48" y="1322" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">Industrial design verdict</text>
  <text x="48" y="1350" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">The geometry is materially more testable. It is not production-cleared until outline conversion and real-process samples establish tolerances.</text>'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} industrial execution proof",
        "Not approved. Simulated equipment plate, material-scale table, facility signage, and document-spine applications test the same OVW-F01-06 geometry without claiming real production results.",
        width,
        height,
        body,
    )


def expected_outputs() -> dict[Path, str]:
    return {
        MASTER_DIR / f"{CANDIDATE_ID}-positive.svg": master_svg(POSITIVE),
        MASTER_DIR / f"{CANDIDATE_ID}-reversed.svg": master_svg(REVERSED),
        ROOT / "geometry-comparison.svg": render_geometry_comparison(),
        ROOT / "size-legibility.svg": render_size_sheet(),
        ROOT / "brand-air.svg": render_brand_air_sheet(),
        ROOT / "industrial-contexts.svg": render_industrial_sheet(),
    }


def terminal_angle_delta() -> float:
    first = S_SEGMENTS[0]
    last = S_SEGMENTS[-1]
    start = (first[1][0] - first[0][0], first[1][1] - first[0][1])
    end = (last[3][0] - last[2][0], last[3][1] - last[2][1])
    cross = start[0] * end[1] - start[1] * end[0]
    dot = start[0] * end[0] + start[1] * end[1]
    if dot <= 0:
        raise ValueError("S terminal tangents point in opposing directions")
    return math.degrees(math.atan2(abs(cross), dot))


def assert_same_direction(incoming: tuple[float, float], outgoing: tuple[float, float], label: str) -> None:
    cross = incoming[0] * outgoing[1] - incoming[1] * outgoing[0]
    dot = incoming[0] * outgoing[0] + incoming[1] * outgoing[1]
    if abs(cross) > 1e-7 or dot <= 0:
        raise ValueError(f"{label} is not tangent-continuous")


def validate_geometry() -> None:
    if ORIGINS != (1.0, 141.0, 274.0, 417.0, 556.0):
        raise ValueError(f"unexpected glyph origins: {ORIGINS}")
    if ORIGINS[-1] + FINAL_E_ARM != VISIBLE_INK_X + VISIBLE_INK_WIDTH:
        raise ValueError("final E bound does not match declared visible ink")
    if ARTBOARD_WIDTH != VISIBLE_INK_WIDTH + 2:
        raise ValueError("master must retain one unit of trim allowance per side")
    if E_BOTTOM_ARM != GLYPH_WIDTHS[1] or E_BOTTOM_ARM != GLYPH_WIDTHS[-1]:
        raise ValueError("E nominal widths and bottom arms must resolve to one rule")
    if FINAL_E_ARM != GLYPH_WIDTHS[0]:
        raise ValueError("final E continuation must resolve to the opening V width")
    if FINAL_E_EXTENSION != 10.0:
        raise ValueError("final E must remain a quiet ten-unit continuation")
    if V_MICRO_FLAT != 4.0:
        raise ValueError("V production micro-flat changed")

    top_aperture = 70.0 - 27.0
    bottom_aperture = 139.0 - 94.0
    if top_aperture < 43.0 or bottom_aperture < 45.0:
        raise ValueError("E apertures are below the institutional-growth gate")
    r_counter = (R_BOWL_SEGMENTS[-1][-1][1] - R_BOWL_SEGMENTS[0][0][1]) - POSITIVE.r_bowl
    if r_counter < 36.0:
        raise ValueError("R counter is below the legibility gate")
    if terminal_angle_delta() >= 0.25:
        raise ValueError("S terminal tangents are not optically parallel")
    for index, (current, following) in enumerate(zip(S_SEGMENTS, S_SEGMENTS[1:]), start=1):
        incoming = (current[3][0] - current[2][0], current[3][1] - current[2][1])
        outgoing = (following[1][0] - following[0][0], following[1][1] - following[0][1])
        assert_same_direction(incoming, outgoing, f"S join {index}")
    for index, (current, following) in enumerate(zip(R_BOWL_SEGMENTS, R_BOWL_SEGMENTS[1:]), start=1):
        incoming = (current[3][0] - current[2][0], current[3][1] - current[2][1])
        outgoing = (following[1][0] - following[0][0], following[1][1] - following[0][1])
        assert_same_direction(incoming, outgoing, f"R bowl join {index}")
    for metrics in (POSITIVE, REVERSED):
        sx0, sy0, sx1, sy1 = s_conservative_ink_bounds(metrics)
        s_absolute_left = ORIGINS[3] + sx0
        s_absolute_right = ORIGINS[3] + sx1
        if (
            s_absolute_left < VISIBLE_INK_X
            or sy0 < 0
            or s_absolute_right >= ORIGINS[4]
            or sy1 > ARTBOARD_HEIGHT
        ):
            raise ValueError(f"S {metrics.polarity} stroke bounds clip the master viewBox")

    if shape_hash(POSITIVE) == shape_hash(REVERSED):
        raise ValueError("positive and reversed optical masters must differ")
    for positive, reversed_value in (
        (POSITIVE.v_diagonal, REVERSED.v_diagonal),
        (POSITIVE.e_vertical, REVERSED.e_vertical),
        (POSITIVE.e_horizontal, REVERSED.e_horizontal),
        (POSITIVE.r_bowl, REVERSED.r_bowl),
        (POSITIVE.r_leg, REVERSED.r_leg),
        (POSITIVE.s_curve, REVERSED.s_curve),
    ):
        if abs((positive - reversed_value) - 0.9) > 1e-7:
            raise ValueError("polarity correction must remain a documented 0.9 units")
    if REVERSED.edge_inset != 0.45:
        raise ValueError("reversed exposed terminals must retract 0.45 units")

    spine_bounds = (
        SPINE_MARK_X,
        SPINE_MARK_Y - SPINE_MARK_VISIBLE_WIDTH,
        SPINE_MARK_X + ARTBOARD_HEIGHT * SPINE_MARK_SCALE,
        SPINE_MARK_Y,
    )
    spine_container = (SPINE_X, SPINE_Y, SPINE_X + SPINE_WIDTH, SPINE_Y + SPINE_HEIGHT)
    if not (
        spine_bounds[0] >= spine_container[0]
        and spine_bounds[1] >= spine_container[1]
        and spine_bounds[2] <= spine_container[2]
        and spine_bounds[3] <= spine_container[3]
    ):
        raise ValueError("rotated document-spine wordmark leaves its dark substrate")

    def channel_luminance(channel: int) -> float:
        normalized = channel / 255
        return normalized / 12.92 if normalized <= 0.04045 else ((normalized + 0.055) / 1.055) ** 2.4

    def luminance(color: str) -> float:
        channels = tuple(int(color[index : index + 2], 16) for index in (1, 3, 5))
        red, green, blue = (channel_luminance(channel) for channel in channels)
        return 0.2126 * red + 0.7152 * green + 0.0722 * blue

    light, dark = sorted((luminance(PLATE_SURFACE), luminance(PLATE_INK)), reverse=True)
    if (light + 0.05) / (dark + 0.05) < 4.5:
        raise ValueError("equipment-plate small text contrast is below 4.5:1")

    preferred_extension = 96 * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH
    exception_extension = 64 * FINAL_E_EXTENSION / VISIBLE_INK_WIDTH
    if preferred_extension < 1.4 or exception_extension > 1.0:
        raise ValueError("final E continuation no longer meets the quiet size window")


def validate_structure(outputs: dict[Path, str], *, check_content: bool) -> None:
    validate_geometry()
    for path, expected in outputs.items():
        if not path.is_file():
            raise ValueError(f"missing generated file: {path}")
        actual = path.read_text(encoding="utf-8")
        if check_content and actual != expected:
            raise ValueError(f"generated file is stale or manually edited: {path}")
        try:
            root = ET.fromstring(actual)
        except ET.ParseError as exc:
            raise ValueError(f"invalid SVG XML: {path}: {exc}") from exc
        if root.tag != f"{{{SVG_NS}}}svg" or not root.attrib.get("viewBox"):
            raise ValueError(f"invalid SVG root or viewBox: {path}")
        title = root.find(f"{{{SVG_NS}}}title")
        desc = root.find(f"{{{SVG_NS}}}desc")
        if title is None or desc is None or not (title.text or "").strip() or not (desc.text or "").strip():
            raise ValueError(f"missing accessible title or description: {path}")
        if "not approved" not in f"{title.text} {desc.text}".lower():
            raise ValueError(f"missing not-approved status: {path}")

        candidate_ids = set(re.findall(r"OVW-F\d{2}-\d{2}", actual))
        if candidate_ids != {CANDIDATE_ID}:
            raise ValueError(f"out-of-scope candidate IDs in {path}: {sorted(candidate_ids)}")
        forbidden = (
            "<image",
            "<symbol",
            "<filter",
            "<linearGradient",
            "<radialGradient",
            "scale(-1",
            "rotate(180",
        )
        if any(token in actual for token in forbidden):
            raise ValueError(f"forbidden rescue, mirror, or effect in {path}")

        if path.parent == MASTER_DIR:
            if "<text" in actual:
                raise ValueError(f"font-rendered text found in master: {path}")
            metadata_node = root.find(f"{{{SVG_NS}}}metadata")
            if metadata_node is None or not metadata_node.text:
                raise ValueError(f"missing master metadata: {path}")
            metadata = json.loads(metadata_node.text)
            polarity = metadata.get("polarity")
            if polarity not in POLARITIES:
                raise ValueError(f"invalid master polarity: {path}")
            if metadata.get("shapeHash") != shape_hash(POLARITIES[polarity]):
                raise ValueError(f"master shape hash mismatch: {path}")
            if metadata.get("newCandidateAdded") is not False:
                raise ValueError(f"new candidate flag changed: {path}")
            if metadata.get("standaloneSymbolAdded") is not False:
                raise ValueError(f"standalone symbol flag changed: {path}")
            if metadata.get("directFutureBrandEncodingAdded") is not False:
                raise ValueError(f"future-brand encoding flag changed: {path}")

    brand_air = outputs[ROOT / "brand-air.svg"]
    for context in BRAND_CONTEXTS:
        if f">{context}<" not in brand_air:
            raise ValueError(f"missing brand-air context: {context}")
    industrial = outputs[ROOT / "industrial-contexts.svg"]
    for context in INDUSTRIAL_CONTEXTS:
        if f">{context}<" not in industrial:
            raise ValueError(f"missing industrial context: {context}")

    size_sheet = ET.fromstring(outputs[ROOT / "size-legibility.svg"])
    for element in size_sheet.iter():
        declared_width = element.attrib.get("data-visible-width")
        if declared_width is None:
            continue
        match = re.search(r"scale\(([-+0-9.eE]+)\)", element.attrib.get("transform", ""))
        if match is None:
            raise ValueError("size-proof mark is missing a serialized scale")
        rendered_width = float(match.group(1)) * VISIBLE_INK_WIDTH
        if abs(rendered_width - float(declared_width)) > 1e-6:
            raise ValueError(
                f"serialized mark width {rendered_width} differs from declared width {declared_width}"
            )


def write_outputs(outputs: dict[Path, str]) -> None:
    for path, source in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify exact generated content, XML, accessibility, scope, geometry gates, and metadata",
    )
    args = parser.parse_args()
    outputs = expected_outputs()
    if not args.check:
        write_outputs(outputs)
    validate_structure(outputs, check_content=True)
    action = "Validated" if args.check else "Generated and validated"
    print(f"{action} {len(outputs)} {CANDIDATE_ID} institutional-growth SVGs in {ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
