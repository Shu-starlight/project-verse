#!/usr/bin/env python3
"""Generate the single-candidate OVW-F01-06 inevitable-refinement proofs.

This phase does not create a new logo direction or standalone symbol. It redraws
the existing Final-E Next Arm lead proof with production-oriented optical
geometry, separate positive/reversed masters, tight artwork bounds, and
deterministic environment evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MASTER_DIR = ROOT / "master"
SOURCE_PROOF = ROOT.parent / "stress-test" / "optical-proofs" / "OVW-F01-06.svg"

SVG_NS = "http://www.w3.org/2000/svg"
CANDIDATE_ID = "OVW-F01-06"
MIDNIGHT = "#070A12"
WHITE = "#FFFFFF"
PAPER = "#F2F4F8"
MUTED = "#5D6678"
ACCENT = "#6758D8"
PASS = "#166534"
WARN = "#9A3412"
FAIL = "#991B1B"

# The artwork master is tightly trimmed. Clear space belongs to usage rules,
# not baked-in transparent canvas.
ARTBOARD_WIDTH = 709.0
ARTBOARD_HEIGHT = 166.0
VISIBLE_INK_X = 1.0
VISIBLE_INK_WIDTH = 707.0
CAP_TOP = 3.0
BASELINE = 163.0
CAP_HEIGHT = 160.0
CLEAR_SPACE = 80.0  # 0.5H minimum; compact exception is 0.25H.

GLYPH_WIDTHS = (126.0, 112.0, 128.0, 122.0, 112.0)
PAIR_GAPS = (22.0, 25.0, 22.0, 24.0)
FINAL_E_ARM = 126.0
STANDARD_E_MIDDLE = 84.0

OLD_VISIBLE_X = 139.44
OLD_VISIBLE_TOP = 36.0
OLD_VISIBLE_WIDTH = 721.12

DIGITAL_CONTEXTS = (
    "GitHub",
    "X",
    "Web Header",
    "Favicon",
    "MacBook",
    "iPhone",
    "Presentation",
)
PHYSICAL_CONTEXTS = (
    "Business card",
    "Aluminum engraving",
    "Embroidery",
    "Signage",
)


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
    v_diagonal=25.0,
    e_vertical=24.0,
    e_horizontal=22.0,
    r_bowl=23.5,
    r_leg=24.0,
    s_curve=23.5,
    edge_inset=0.0,
)

REVERSED = OpticalMetrics(
    polarity="reversed",
    v_diagonal=24.2,
    e_vertical=23.2,
    e_horizontal=21.2,
    r_bowl=22.7,
    r_leg=23.2,
    s_curve=22.7,
    edge_inset=0.4,
)

POLARITIES = {metrics.polarity: metrics for metrics in (POSITIVE, REVERSED)}


def number(value: float) -> str:
    if abs(value - round(value)) < 1e-7:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def rect(x: float, y: float, width: float, height: float, *, fill: str = "currentColor") -> str:
    return (
        f'<rect x="{number(x)}" y="{number(y)}" width="{number(width)}" '
        f'height="{number(height)}" fill="{fill}"/>'
    )


def origins() -> tuple[float, ...]:
    positions = [VISIBLE_INK_X]
    for index in range(4):
        positions.append(positions[-1] + GLYPH_WIDTHS[index] + PAIR_GAPS[index])
    return tuple(positions)


ORIGINS = origins()


def glyph_v(x: float, metrics: OpticalMetrics) -> str:
    inset = metrics.edge_inset
    top_y = CAP_TOP + inset
    outer_left = x + inset
    outer_right = x + GLYPH_WIDTHS[0] - inset
    inner_left = x + metrics.v_diagonal
    inner_right = x + GLYPH_WIDTHS[0] - metrics.v_diagonal
    inner_apex_x = x + 64.0
    outer_apex_left = x + 63.0 + inset * 0.35
    outer_apex_right = x + 65.0 - inset * 0.35
    inner_apex_y = CAP_TOP + 126.0 + inset
    outer_apex_y = CAP_TOP + 162.0 - inset
    d = (
        f"M {number(outer_left)} {number(top_y)} "
        f"L {number(inner_left)} {number(top_y)} "
        f"L {number(inner_apex_x)} {number(inner_apex_y)} "
        f"L {number(inner_right)} {number(top_y)} "
        f"L {number(outer_right)} {number(top_y)} "
        f"L {number(outer_apex_right)} {number(outer_apex_y)} "
        f"L {number(outer_apex_left)} {number(outer_apex_y)} Z"
    )
    return f'<path d="{d}" fill="currentColor" fill-rule="nonzero"/>'


def glyph_e(x: float, metrics: OpticalMetrics, *, final: bool) -> list[str]:
    inset = metrics.edge_inset
    vertical_x = x + inset
    vertical_y = CAP_TOP + inset
    vertical_height = CAP_HEIGHT - 2 * inset
    horizontal_y_offset = (22.0 - metrics.e_horizontal) / 2
    top_y = CAP_TOP + horizontal_y_offset
    middle_y = CAP_TOP + 68.0 + horizontal_y_offset
    bottom_y = BASELINE - 22.0 + horizontal_y_offset
    middle_length = FINAL_E_ARM if final else STANDARD_E_MIDDLE
    return [
        rect(vertical_x, vertical_y, metrics.e_vertical, vertical_height),
        rect(x + inset, top_y, 110.0 - inset, metrics.e_horizontal),
        rect(x + inset, middle_y, middle_length - inset, metrics.e_horizontal),
        rect(x + inset, bottom_y, 112.0 - inset, metrics.e_horizontal),
    ]


def glyph_r(x: float, metrics: OpticalMetrics) -> list[str]:
    inset = metrics.edge_inset
    stem_x = x + inset
    stem_y = CAP_TOP + inset
    stem_height = CAP_HEIGHT - 2 * inset
    bowl_top = CAP_TOP + 12.0
    bowl_bottom = CAP_TOP + 72.0
    bowl_d = (
        f"M {number(x + 12.0)} {number(bowl_top)} "
        f"H {number(x + 74.0)} "
        f"C {number(x + 86.0)} {number(bowl_top)} {number(x + 93.0)} {number(CAP_TOP + 23.0)} "
        f"{number(x + 93.0)} {number(CAP_TOP + 42.0)} "
        f"C {number(x + 93.0)} {number(CAP_TOP + 61.0)} {number(x + 86.0)} {number(bowl_bottom)} "
        f"{number(x + 74.0)} {number(bowl_bottom)} "
        f"H {number(x + 12.0)}"
    )

    leg_inset = (24.0 - metrics.r_leg) / 2
    leg_d = (
        f"M {number(x + 54.0 + leg_inset)} {number(CAP_TOP + 76.0)} "
        f"C {number(x + 62.0 + leg_inset)} {number(CAP_TOP + 76.0)} "
        f"{number(x + 71.0 - leg_inset)} {number(CAP_TOP + 79.0)} "
        f"{number(x + 77.0 - leg_inset)} {number(CAP_TOP + 87.0)} "
        f"L {number(x + 126.0 - leg_inset)} {number(BASELINE - inset)} "
        f"L {number(x + 102.0 + leg_inset)} {number(BASELINE - inset)} "
        f"L {number(x + 61.0 + leg_inset)} {number(CAP_TOP + 94.0)} "
        f"C {number(x + 58.0 + leg_inset)} {number(CAP_TOP + 89.0)} "
        f"{number(x + 55.0 + leg_inset)} {number(CAP_TOP + 82.0)} "
        f"{number(x + 54.0 + leg_inset)} {number(CAP_TOP + 76.0)} Z"
    )
    return [
        rect(stem_x, stem_y, metrics.e_vertical, stem_height),
        (
            f'<path d="{bowl_d}" fill="none" stroke="currentColor" '
            f'stroke-width="{number(metrics.r_bowl)}" stroke-linecap="butt" stroke-linejoin="round"/>'
        ),
        f'<path d="{leg_d}" fill="currentColor"/>',
    ]


def glyph_s(x: float, metrics: OpticalMetrics) -> str:
    # These controls preserve the original F01 S proportions while making the
    # upper-left and lower-right joins tangent-continuous. Terminals stay flat;
    # no new symbol or decorative cut is introduced.
    d = (
        f"M {number(x + 104.92)} {number(CAP_TOP + 24.0)} "
        f"C {number(x + 93.94)} {number(CAP_TOP - 0.8)} {number(x + 27.2)} {number(CAP_TOP + 1.2)} "
        f"{number(x + 18.3)} {number(CAP_TOP + 43.2)} "
        f"C {number(x + 11.6)} {number(CAP_TOP + 74.8)} {number(x + 32.94)} {number(CAP_TOP + 78.4)} "
        f"{number(x + 61.0)} {number(CAP_TOP + 86.4)} "
        f"C {number(x + 95.16)} {number(CAP_TOP + 96.0)} {number(x + 118.0)} {number(CAP_TOP + 105.7)} "
        f"{number(x + 107.36)} {number(CAP_TOP + 129.6)} "
        f"C {number(x + 95.1)} {number(CAP_TOP + 157.2)} {number(x + 26.84)} {number(CAP_TOP + 158.4)} "
        f"{number(x + 14.64)} {number(CAP_TOP + 132.8)}"
    )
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


def svg_document(title: str, desc: str, width: int, height: int, body: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {width} {height}" width="{width}" height="{height}"
  role="img" aria-labelledby="document-title document-desc">
  <title id="document-title">{html.escape(title)}</title>
  <desc id="document-desc">{html.escape(desc)}</desc>
{body}
</svg>
'''


def master_svg(metrics: OpticalMetrics) -> str:
    default_color = WHITE if metrics.polarity == "reversed" else MIDNIGHT
    metadata = {
        "candidateId": CANDIDATE_ID,
        "kind": f"inevitable refinement {metrics.polarity} optical master",
        "status": "Exploratory — not approved",
        "source": "../../stress-test/optical-proofs/OVW-F01-06.svg",
        "polarity": metrics.polarity,
        "metrics": asdict(metrics),
        "glyphWidths": GLYPH_WIDTHS,
        "pairGaps": PAIR_GAPS,
        "finalEArm": FINAL_E_ARM,
        "visibleInkWidth": VISIBLE_INK_WIDTH,
        "clearSpaceMinimum": CLEAR_SPACE,
        "shapeHash": shape_hash(metrics),
        "standaloneSymbolAdded": False,
        "artwork": "custom SVG geometry; no font dependency",
    }
    metadata_json = html.escape(json.dumps(metadata, ensure_ascii=False, sort_keys=True))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {number(ARTBOARD_WIDTH)} {number(ARTBOARD_HEIGHT)}" role="img"
  aria-labelledby="{CANDIDATE_ID}-{metrics.polarity}-title {CANDIDATE_ID}-{metrics.polarity}-desc"
  data-candidate-id="{CANDIDATE_ID}" data-polarity="{metrics.polarity}"
  data-shape-hash="{shape_hash(metrics)}" style="color:var(--verse-mark-color, {default_color})">
  <title id="{CANDIDATE_ID}-{metrics.polarity}-title">Exploratory {CANDIDATE_ID} refined {metrics.polarity} wordmark</title>
  <desc id="{CANDIDATE_ID}-{metrics.polarity}-desc">Not approved. Optical refinement of the existing OVW-F01-06 VERSE wordmark; no new logo direction or standalone symbol.</desc>
  <metadata>{metadata_json}</metadata>
  <g id="{CANDIDATE_ID}-refined-{metrics.polarity}-wordmark" aria-label="VERSE" color="currentColor">
    {render_geometry(metrics)}
  </g>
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
        f'<g transform="translate({number(translate_x)} {number(y)}) scale({number(scale)})" '
        f'color="{color}" opacity="{number(opacity)}">\n'
        f'    {render_geometry(metrics)}\n'
        "  </g>"
    )


def old_geometry() -> str:
    source = SOURCE_PROOF.read_text(encoding="utf-8")
    match = re.search(
        r'<g id="OVW-F01-06-optical-wordmark"[^>]*>\s*(.*?)\s*</g>',
        source,
        flags=re.DOTALL,
    )
    if match is None:
        raise ValueError(f"cannot locate source proof geometry: {SOURCE_PROOF}")
    return match.group(1)


def old_mark_group(x: float, y: float, visible_width: float, color: str) -> str:
    scale = visible_width / OLD_VISIBLE_WIDTH
    translate_x = x - OLD_VISIBLE_X * scale
    translate_y = y - OLD_VISIBLE_TOP * scale
    return (
        f'<g transform="translate({number(translate_x)} {number(translate_y)}) scale({number(scale)})" '
        f'color="{color}" fill="currentColor">\n    {old_geometry()}\n  </g>'
    )


def status_banner(width: int, text: str) -> str:
    return f'''  <rect x="48" y="104" width="{width - 96}" height="38" rx="19" fill="#E6E2FF"/>
  <text x="68" y="129" fill="#352B86" font-family="Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="0.5">{html.escape(text)}</text>'''


def render_geometry_comparison() -> str:
    width, height = 1800, 1220
    comparison_width = 690.0
    construction_width = 1500.0
    scale = construction_width / VISIBLE_INK_WIDTH
    construction_x = 150.0
    construction_y = 600.0
    gap_centers = [
        ORIGINS[index] + GLYPH_WIDTHS[index] + PAIR_GAPS[index] / 2
        for index in range(4)
    ]
    gap_labels = []
    for index, center in enumerate(gap_centers):
        x = construction_x + (center - VISIBLE_INK_X) * scale
        gap_labels.append(
            f'<line x1="{number(x)}" y1="{number(construction_y + 360)}" x2="{number(x)}" y2="{number(construction_y + 390)}" stroke="{ACCENT}"/>'
        )
        gap_labels.append(
            f'<text x="{number(x)}" y="{number(construction_y + 414)}" fill="{ACCENT}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700">{number(PAIR_GAPS[index])}</text>'
        )

    cap_y = construction_y + CAP_TOP * scale
    baseline_y = construction_y + BASELINE * scale
    middle_y = construction_y + (CAP_TOP + 79.0) * scale
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">{CANDIDATE_ID} · INEVITABLE REFINEMENT</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">One lead proof, one idea, one controlled redraw. No new candidate and no standalone symbol.</text>
{status_banner(width, "EXPLORATORY REFINED LEAD PROOF · NOT AN APPROVED VERSE LOGO")}
  <rect x="48" y="176" width="824" height="330" rx="18" fill="{WHITE}" stroke="#D7DCE5"/>
  <text x="78" y="214" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14" font-weight="700">BEFORE · STRESS-TEST OPTICAL PROOF</text>
  {old_mark_group(110, 266, comparison_width, MIDNIGHT)}
  <text x="78" y="474" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">Primitive V apex · split R bowl · uniform 24.5 stroke · 721.12 visible units</text>
  <rect x="900" y="176" width="852" height="330" rx="18" fill="{MIDNIGHT}"/>
  <text x="930" y="214" fill="{WHITE}" opacity="0.68" font-family="Arial, sans-serif" font-size="14" font-weight="700">AFTER · SAME CANDIDATE / REVERSED OPTICAL MASTER</text>
  {mark_group(970, 270, comparison_width, WHITE, polarity="reversed")}
  <text x="930" y="474" fill="{WHITE}" opacity="0.64" font-family="Arial, sans-serif" font-size="13">2-unit V micro-flat · continuous R/S curves · optical stroke classes · 707 visible units</text>
  <rect x="48" y="540" width="1704" height="626" rx="18" fill="{WHITE}" stroke="#D7DCE5"/>
  <text x="78" y="578" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="17" font-weight="700">CONSTRUCTION · VISIBLE INK BOUNDS, NOT PADDED VIEWBOX WIDTH</text>
  <line x1="{construction_x}" y1="{number(cap_y)}" x2="{construction_x + construction_width}" y2="{number(cap_y)}" stroke="#AEB6C3" stroke-dasharray="5 5"/>
  <line x1="{construction_x}" y1="{number(middle_y)}" x2="{construction_x + construction_width}" y2="{number(middle_y)}" stroke="#D4D9E1" stroke-dasharray="4 6"/>
  <line x1="{construction_x}" y1="{number(baseline_y)}" x2="{construction_x + construction_width}" y2="{number(baseline_y)}" stroke="#AEB6C3" stroke-dasharray="5 5"/>
  <text x="78" y="{number(cap_y + 5)}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">CAP</text>
  <text x="78" y="{number(middle_y + 5)}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">OPTICAL MID</text>
  <text x="78" y="{number(baseline_y + 5)}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">BASE</text>
  {mark_group(construction_x, construction_y, construction_width, MIDNIGHT)}
  {''.join(gap_labels)}
  <text x="78" y="1110" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Widths</text>
  <text x="142" y="1110" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">126 / 112 / 128 / 122 / 112 · pair gaps 22 / 25 / 22 / 24</text>
  <text x="790" y="1110" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Final E</text>
  <text x="856" y="1110" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">middle arm 126 = opening V width 126 · one exception only</text>
  <text x="78" y="1138" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">Clear space</text>
  <text x="164" y="1138" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">minimum 0.5H (80 units); compact exception 0.25H; never baked into the master canvas</text>'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} inevitable refinement comparison",
        "Not approved. Before-and-after optical construction evidence for the same OVW-F01-06 wordmark; no new logo direction or standalone symbol.",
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
        extension = size * (FINAL_E_ARM - GLYPH_WIDTHS[-1]) / VISIBLE_INK_WIDTH
        if size >= 96:
            verdict, color = "PREFERRED", PASS
        elif size == 64:
            verdict, color = "EXCEPTION MINIMUM", WARN
        elif size == 48:
            verdict, color = "DEGRADED", WARN
        else:
            verdict, color = "IDENTITY FAIL", FAIL
        rows.append(
            f'''  <g id="size-{size}">
    <text x="48" y="{y + 42}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{size}px</text>
    <text x="48" y="{y + 68}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11">cap {number(cap)} · stem {number(stroke)} · E +{number(extension)}</text>
    <text x="48" y="{y + 96}" fill="{color}" font-family="Arial, sans-serif" font-size="11" font-weight="700">{verdict}</text>
    <rect x="230" y="{y}" width="730" height="150" rx="14" fill="{WHITE}" stroke="#D7DCE5"/>
    <rect x="990" y="{y}" width="730" height="150" rx="14" fill="{MIDNIGHT}"/>
    <text x="250" y="{y + 24}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11" font-weight="700">POSITIVE · ACTUAL VISIBLE INK WIDTH</text>
    <text x="1010" y="{y + 24}" fill="{WHITE}" opacity="0.62" font-family="Arial, sans-serif" font-size="11" font-weight="700">REVERSED · SEPARATE OPTICAL MASTER</text>
    {mark_group(260, y + 52, size, MIDNIGHT)}
    {mark_group(1020, y + 52, size, WHITE, polarity="reversed")}
  </g>'''
        )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">VISIBLE-INK SIZE PROOF</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Sizes refer to the actual 707-unit ink width. Preferred digital use remains 96px+; 64px is a controlled exception.</text>
{status_banner(width, "SAME OVW-F01-06 GEOMETRY · POSITIVE / REVERSED OPTICAL MASTERS")}
{chr(10).join(rows)}'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} visible-ink size proof",
        "Not approved. The same refined OVW-F01-06 wordmark shown at actual visible widths from 16 to 256 pixels on light and dark backgrounds.",
        width,
        height,
        body,
    )


def verdict(text: str, x: float, y: float, color: str) -> str:
    return f'<text x="{number(x)}" y="{number(y)}" fill="{color}" font-family="Arial, sans-serif" font-size="11" font-weight="700">{html.escape(text)}</text>'


def digital_art(context: str, x: float, y: float, width: float, height: float) -> str:
    art: list[str] = []
    if context == "GitHub":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#FFFFFF" stroke="#D0D7DE"/>',
                f'<rect x="{x}" y="{y}" width="{width}" height="38" rx="10" fill="#F6F8FA"/>',
                f'<circle cx="{x + 38}" cy="{y + 78}" r="20" fill="{MIDNIGHT}"/>',
                mark_group(x + 24, y + 73, 28, WHITE, polarity="reversed"),
                f'<text x="{x + 72}" y="{y + 74}" fill="#1F2328" font-family="Arial, sans-serif" font-size="14" font-weight="700">VERSE / project-verse</text>',
                f'<rect x="{x + 24}" y="{y + 120}" width="{width - 48}" height="86" rx="8" fill="#F6F8FA" stroke="#D8DEE4"/>',
                mark_group(x + 48, y + 140, 140, MIDNIGHT),
                verdict("HEADER PASS · AVATAR FORMAT FAIL", x + 218, y + 169, WARN),
            ]
        )
    elif context == "X":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#000000"/>',
                f'<circle cx="{x + 58}" cy="{y + 70}" r="25" fill="#FFFFFF"/>',
                mark_group(x + 39, y + 65, 38, MIDNIGHT),
                f'<text x="{x + 100}" y="{y + 68}" fill="#E7E9EA" font-family="Arial, sans-serif" font-size="14" font-weight="700">VERSE</text>',
                f'<rect x="{x + 24}" y="{y + 122}" width="{width - 48}" height="84" rx="8" fill="#080808" stroke="#2F3336"/>',
                mark_group(x + 48, y + 143, 160, WHITE, polarity="reversed"),
                verdict("COVER PASS · AVATAR FORMAT FAIL", x + 238, y + 172, WARN),
            ]
        )
    elif context == "Web Header":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#FFFFFF" stroke="#D7DCE5"/>',
                mark_group(x + 34, y + 34, 160, MIDNIGHT),
                f'<text x="{x + width - 212}" y="{y + 65}" fill="#4D5565" font-family="Arial, sans-serif" font-size="11">ABOUT　WORK　CONTACT</text>',
                f'<line x1="{x}" y1="{y + 90}" x2="{x + width}" y2="{y + 90}" stroke="#E4E7EC"/>',
                f'<text x="{x + 34}" y="{y + 145}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="21" font-weight="700">Build the Next Verse.</text>',
                verdict("PRIMARY USE · PASS CANDIDATE AT 128PX+", x + 34, y + 190, PASS),
            ]
        )
    elif context == "Favicon":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#F6F7F9" stroke="#D7DCE5"/>',
                f'<rect x="{x + 26}" y="{y + 34}" width="16" height="16" fill="#FFFFFF" stroke="#AEB6C3"/>',
                mark_group(x + 26, y + 40, 16, MIDNIGHT),
                f'<text x="{x + 58}" y="{y + 47}" fill="#343A46" font-family="Arial, sans-serif" font-size="12">16px browser tab</text>',
                f'<rect x="{x + 26}" y="{y + 84}" width="32" height="32" fill="{MIDNIGHT}"/>',
                mark_group(x + 26, y + 96, 32, WHITE, polarity="reversed"),
                f'<text x="{x + 74}" y="{y + 104}" fill="#343A46" font-family="Arial, sans-serif" font-size="12">32px square</text>',
                verdict("FORMAT FAIL · DO NOT DISTORT OR CROP", x + 26, y + 170, FAIL),
                f'<text x="{x + 26}" y="{y + 194}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11">A square identity asset remains a separate future decision.</text>',
            ]
        )
    elif context == "MacBook":
        art.extend(
            [
                f'<rect x="{x + 60}" y="{y + 18}" width="{width - 120}" height="174" rx="10" fill="#15171C"/>',
                f'<rect x="{x + 68}" y="{y + 28}" width="{width - 136}" height="154" fill="#FFFFFF"/>',
                mark_group(x + 92, y + 52, 160, MIDNIGHT),
                f'<line x1="{x + 68}" y1="{y + 104}" x2="{x + width - 68}" y2="{y + 104}" stroke="#E2E6EC"/>',
                f'<polygon points="{x + 28},{y + 192} {x + width - 28},{y + 192} {x + width - 2},{y + 216} {x + 2},{y + 216}" fill="#B8BEC7"/>',
                verdict("PASS CANDIDATE · LIGHT / DARK MASTER", x + 92, y + 151, PASS),
            ]
        )
    elif context == "iPhone":
        art.extend(
            [
                f'<rect x="{x + 34}" y="{y + 18}" width="250" height="208" rx="28" fill="#15171C"/>',
                f'<rect x="{x + 43}" y="{y + 28}" width="232" height="188" rx="21" fill="#FFFFFF"/>',
                mark_group(x + 62, y + 55, 112, MIDNIGHT),
                verdict("MOBILE WEB PASS", x + 62, y + 116, PASS),
                f'<rect x="{x + 356}" y="{y + 62}" width="64" height="64" rx="15" fill="{MIDNIGHT}"/>',
                mark_group(x + 362, y + 88, 52, WHITE, polarity="reversed"),
                verdict("APP ICON FORMAT FAIL", x + 338, y + 158, FAIL),
            ]
        )
    elif context == "Presentation":
        slide_w, slide_h = 420.0, 236.25
        slide_x = x + (width - slide_w) / 2
        slide_y = y - 2
        art.extend(
            [
                f'<rect x="{number(slide_x)}" y="{number(slide_y)}" width="{slide_w}" height="{number(slide_h)}" rx="5" fill="{MIDNIGHT}"/>',
                mark_group(slide_x + 60, slide_y + 48, 300, WHITE, polarity="reversed"),
                f'<text x="{x + width / 2}" y="{slide_y + 145}" fill="{WHITE}" opacity="0.72" text-anchor="middle" font-family="Arial, sans-serif" font-size="13">Build the Next Verse.</text>',
                verdict("COVER PASS · 128PX CORNER MINIMUM", slide_x + 60, slide_y + 202, PASS),
            ]
        )
    else:
        raise ValueError(f"unknown digital context: {context}")
    return "\n    ".join(art)


def render_digital_sheet() -> str:
    width = 1660
    card_w, card_h = 760, 290
    gap_x, gap_y = 36, 34
    rows = (len(DIGITAL_CONTEXTS) + 1) // 2
    height = 174 + rows * (card_h + gap_y) + 30
    cards: list[str] = []
    for index, context in enumerate(DIGITAL_CONTEXTS):
        column, row = index % 2, index // 2
        x = 52 + column * (card_w + gap_x)
        y = 166 + row * (card_h + gap_y)
        cards.append(
            f'''  <g id="digital-{index}">
    <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="16" fill="{WHITE}" stroke="#D7DCE5"/>
    <text x="{x + 18}" y="{y + 28}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">{html.escape(context)}</text>
    {digital_art(context, x + 18, y + 40, card_w - 36, card_h - 56)}
  </g>'''
        )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">DIGITAL ENVIRONMENT PROOF · SINGLE LEAD</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Horizontal applications are the wordmark's job. Square identity failures remain visible and out of scope.</text>
{status_banner(width, "OVW-F01-06 ONLY · NO MONOGRAM, CROP, CONDENSING, OR RESCUE SYMBOL")}
{chr(10).join(cards)}'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} digital environment proof",
        "Not approved. Refined OVW-F01-06 tested in GitHub, X, web header, favicon, MacBook, iPhone, and presentation contexts without a standalone symbol.",
        width,
        height,
        body,
    )


def physical_art(context: str, x: float, y: float, width: float, height: float) -> str:
    art: list[str] = []
    if context == "Business card":
        card_w, card_h = 520.0, 292.0
        card_x, card_y = x + (width - card_w) / 2, y + 10
        art.extend(
            [
                f'<rect x="{number(card_x + 10)}" y="{number(card_y + 12)}" width="{card_w}" height="{card_h}" rx="8" fill="#C9CFD9" opacity="0.55"/>',
                f'<rect x="{number(card_x)}" y="{number(card_y)}" width="{card_w}" height="{card_h}" rx="8" fill="{WHITE}" stroke="#CCD2DC"/>',
                mark_group(card_x + 34, card_y + 42, 260, MIDNIGHT),
                f'<text x="{number(card_x + 34)}" y="{number(card_y + 168)}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="15" font-weight="700">Name Surname</text>',
                f'<text x="{number(card_x + 34)}" y="{number(card_y + 191)}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11">VERSE</text>',
                verdict("32MM PASS CANDIDATE · REAL PRINT REQUIRED", card_x + 34, card_y + 248, WARN),
            ]
        )
    elif context == "Aluminum engraving":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#B7BDC5"/>',
                f'<path d="M {x + 10} {y + 28} H {x + width - 10} M {x + 10} {y + 72} H {x + width - 10} M {x + 10} {y + 116} H {x + width - 10} M {x + 10} {y + 160} H {x + width - 10} M {x + 10} {y + 204} H {x + width - 10}" stroke="#C9CED4"/>',
                mark_group(x + 100, y + 104, 480, "#505762"),
                verdict("35MM GATE · BURN WIDTH / MATERIAL SAMPLE REQUIRED", x + 44, y + height - 28, WARN),
            ]
        )
    elif context == "Embroidery":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#D8D2C5"/>',
                f'<path d="M {x} {y + 34} H {x + width} M {x} {y + 76} H {x + width} M {x} {y + 118} H {x + width} M {x} {y + 160} H {x + width} M {x} {y + 202} H {x + width}" stroke="#C5BDAE" stroke-dasharray="3 5"/>',
                mark_group(x + 98, y + 104, 490, "#202630"),
                mark_group(x + 99, y + 105, 490, "#F5F1E9", opacity=0.11),
                verdict("65MM GATE · THREAD / FABRIC SAMPLE REQUIRED", x + 44, y + height - 28, WARN),
            ]
        )
    elif context == "Signage":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#DADDE2"/>',
                f'<rect x="{x + 38}" y="{y + 28}" width="{width - 76}" height="{height - 78}" fill="#F4F2ED" stroke="#C5C8CE"/>',
                mark_group(x + 122, y + 114, 450, MIDNIGHT),
                verdict("VECTOR PASS CANDIDATE · DISTANCE / FABRICATION TEST REQUIRED", x + 64, y + height - 26, WARN),
            ]
        )
    else:
        raise ValueError(f"unknown physical context: {context}")
    return "\n    ".join(art)


def render_physical_sheet() -> str:
    width = 1660
    card_w, card_h = 760, 390
    gap_x, gap_y = 36, 34
    height = 174 + 2 * (card_h + gap_y) + 30
    cards: list[str] = []
    for index, context in enumerate(PHYSICAL_CONTEXTS):
        column, row = index % 2, index // 2
        x = 52 + column * (card_w + gap_x)
        y = 166 + row * (card_h + gap_y)
        cards.append(
            f'''  <g id="physical-{index}">
    <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="16" fill="{WHITE}" stroke="#D7DCE5"/>
    <text x="{x + 18}" y="{y + 28}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">{html.escape(context)}</text>
    {physical_art(context, x + 18, y + 40, card_w - 36, card_h - 56)}
  </g>'''
        )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">PHYSICAL ENVIRONMENT PROOF · SINGLE LEAD</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Single-color geometry only. SVG scenes are controlled comparisons, not evidence from production.</text>
{status_banner(width, "OVW-F01-06 ONLY · PRINT, METAL, THREAD, AND SIGNAGE REQUIRE REAL SAMPLES")}
{chr(10).join(cards)}'''
    return svg_document(
        f"Exploratory {CANDIDATE_ID} physical environment proof",
        "Not approved. Refined OVW-F01-06 shown in business-card, aluminum-engraving, embroidery, and signage simulations; real samples remain required.",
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
        ROOT / "digital-contexts.svg": render_digital_sheet(),
        ROOT / "physical-contexts.svg": render_physical_sheet(),
    }


def validate_structure(outputs: dict[Path, str], *, check_content: bool) -> None:
    if ORIGINS != (1.0, 149.0, 286.0, 436.0, 582.0):
        raise ValueError(f"unexpected glyph origins: {ORIGINS}")
    if ORIGINS[-1] + FINAL_E_ARM != VISIBLE_INK_X + VISIBLE_INK_WIDTH:
        raise ValueError("final E bound does not equal the declared visible ink width")
    if FINAL_E_ARM != GLYPH_WIDTHS[0]:
        raise ValueError("final E continuation must resolve to the opening V width")
    if shape_hash(POSITIVE) == shape_hash(REVERSED):
        raise ValueError("positive and reversed optical masters must have distinct geometry")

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
        combined = f"{title.text} {desc.text}".lower()
        if "not approved" not in combined:
            raise ValueError(f"missing not-approved status: {path}")
        ids = set(re.findall(r"OVW-F\d{2}-\d{2}", actual))
        if ids != {CANDIDATE_ID}:
            raise ValueError(f"out-of-scope candidate IDs in {path}: {sorted(ids)}")
        forbidden = ("<image", "<symbol", "<filter", "<linearGradient", "<radialGradient")
        if any(token in actual for token in forbidden):
            raise ValueError(f"forbidden rescue device or effect in {path}")

        if path.parent == MASTER_DIR:
            if "<text" in actual:
                raise ValueError(f"font-rendered text found in master artwork: {path}")
            metadata_node = root.find(f"{{{SVG_NS}}}metadata")
            if metadata_node is None or not metadata_node.text:
                raise ValueError(f"missing master metadata: {path}")
            metadata = json.loads(metadata_node.text)
            polarity = metadata.get("polarity")
            if polarity not in POLARITIES:
                raise ValueError(f"invalid master polarity: {path}")
            if metadata.get("shapeHash") != shape_hash(POLARITIES[polarity]):
                raise ValueError(f"master shape hash mismatch: {path}")
            if metadata.get("standaloneSymbolAdded") is not False:
                raise ValueError(f"standalone symbol flag changed: {path}")

    digital = outputs[ROOT / "digital-contexts.svg"]
    for context in DIGITAL_CONTEXTS:
        if f">{context}<" not in digital:
            raise ValueError(f"missing digital context: {context}")
    physical = outputs[ROOT / "physical-contexts.svg"]
    for context in PHYSICAL_CONTEXTS:
        if f">{context}<" not in physical:
            raise ValueError(f"missing physical context: {context}")


def write_outputs(outputs: dict[Path, str]) -> None:
    for path, source in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify XML, scope, metadata, hashes, labels, and exact generated content",
    )
    args = parser.parse_args()
    outputs = expected_outputs()
    if not args.check:
        write_outputs(outputs)
    validate_structure(outputs, check_content=True)
    action = "Validated" if args.check else "Generated and validated"
    print(f"{action} {len(outputs)} {CANDIDATE_ID} inevitable-refinement SVGs in {ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
