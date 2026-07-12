#!/usr/bin/env python3
"""Generate the three-candidate VERSE brand stress-test proofs.

This generator imports the original exploration geometry, applies only the
reviewed optical-correction parameters, and builds deterministic SVG evidence.
It never modifies the source variants and never invents a standalone symbol.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import importlib.util
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from types import ModuleType
from typing import Any


ROOT = Path(__file__).resolve().parent
SOURCE_ROOT = ROOT.parent
SOURCE_GENERATOR = SOURCE_ROOT / "generate.py"
PROOFS_DIR = ROOT / "optical-proofs"
SVG_NS = "http://www.w3.org/2000/svg"
MIDNIGHT = "#070A12"
WHITE = "#FFFFFF"
PAPER = "#F2F4F8"
MUTED = "#5D6678"
ACCENT = "#6758D8"

TARGET_IDS = ("OVW-F01-06", "OVW-F05-03", "OVW-F03-04")
SIZES = (16, 24, 32, 48, 64, 96, 256, 1024)
DIGITAL_CONTEXTS = (
    "GitHub",
    "X",
    "LinkedIn",
    "Website Header",
    "Favicon",
    "iPhone",
    "Android",
    "MacBook",
    "Keynote",
)
PHYSICAL_CONTEXTS = (
    "T-shirt",
    "Business card",
    "Print",
    "Embroidery",
    "Laser engraving",
    "Signage",
)

# Parameters are deliberately limited to line weight, spacing, V, R, and the
# final E. The S and every other family-defining parameter remain untouched.
CORRECTIONS: dict[str, dict[str, Any]] = {
    "OVW-F01-06": {
        "stem": 24.5,
        "gap_pattern": [25, 27, 27, 27],
        "v_width": 126,
        "v_apex_shift": 1,
        "r_bowl_height": 84,
        "r_leg_drive": 1,
        "extension": 42,
    },
    "OVW-F05-03": {
        "stem": 23.5,
        "gap_pattern": [26, 27, 28, 27],
        "v_width": 127,
        "v_apex_shift": -1,
        "r_bowl_height": 84,
        "r_leg_drive": 1,
        "extension": 40,
    },
    "OVW-F03-04": {
        "stem": 24.5,
        "gap_pattern": [18, 22, 26, 30],
        "v_width": 126,
        "v_apex_shift": 1,
        "r_bowl_height": 85,
        "r_leg_drive": 0,
        "extension": 35,
    },
}

ALLOWED_CORRECTION_KEYS = {
    "stem",
    "gap_pattern",
    "v_width",
    "v_apex_shift",
    "r_bowl_height",
    "r_leg_drive",
    "extension",
}


def load_source_generator() -> ModuleType:
    """Load the reviewed exploration generator without making it a package."""

    spec = importlib.util.spec_from_file_location("open_verse_wordmark_source", SOURCE_GENERATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load source generator: {SOURCE_GENERATOR}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


SOURCE = load_source_generator()
ORIGINALS = {variant.id: variant for variant in SOURCE.build_variants() if variant.id in TARGET_IDS}


def number(value: float) -> str:
    return SOURCE.number(value)


def proof_variant(candidate_id: str) -> Any:
    original = ORIGINALS[candidate_id]
    params = dict(original.params)
    params.update(CORRECTIONS[candidate_id])
    return SOURCE.Variant(
        number=original.number,
        family_code=original.family_code,
        family_name=original.family_name,
        family_name_ja=original.family_name_ja,
        intent=original.intent,
        params=params,
    )


PROOFS = {candidate_id: proof_variant(candidate_id) for candidate_id in TARGET_IDS}


def shape_hash(variant: Any) -> str:
    return hashlib.sha256(SOURCE.render_shapes(variant).encode("utf-8")).hexdigest()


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
    variant: Any,
    x: float,
    y: float,
    width: float,
    color: str,
    *,
    opacity: float = 1.0,
) -> str:
    """Embed source geometry directly; width is the canonical 1000-unit viewBox."""

    scale = width / SOURCE.VIEWBOX_WIDTH
    return (
        f'<g transform="translate({number(x)} {number(y)}) scale({number(scale)})" '
        f'color="{color}" fill="currentColor" opacity="{number(opacity)}">\n'
        f'      {SOURCE.render_shapes(variant)}\n'
        "    </g>"
    )


def status_banner(width: int, y: int = 104) -> str:
    return f'''  <rect x="48" y="{y}" width="{width - 96}" height="38" rx="19" fill="#E6E2FF"/>
  <text x="68" y="{y + 25}" fill="#352B86" font-family="Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="0.5">EXPLORATORY OPTICAL PROOFS · NOT APPROVED VERSE LOGOS</text>'''


def render_proof_svg(candidate_id: str) -> str:
    variant = PROOFS[candidate_id]
    metadata = {
        "candidateId": candidate_id,
        "kind": "optical proof",
        "status": "Exploratory — not approved",
        "source": f"../../variants/{candidate_id}.svg",
        "allowedAdjustmentsOnly": sorted(CORRECTIONS[candidate_id]),
        "corrections": CORRECTIONS[candidate_id],
        "shapeHash": shape_hash(variant),
        "artwork": "custom SVG paths and primitives; no font dependency",
        "standaloneSymbolAdded": False,
    }
    metadata_json = html.escape(json.dumps(metadata, ensure_ascii=False, sort_keys=True))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {SOURCE.VIEWBOX_WIDTH} {SOURCE.VIEWBOX_HEIGHT}" role="img"
  aria-labelledby="{candidate_id}-optical-title {candidate_id}-optical-desc"
  data-candidate-id="{candidate_id}" data-shape-hash="{shape_hash(variant)}"
  style="color:var(--verse-mark-color, {MIDNIGHT})">
  <title id="{candidate_id}-optical-title">{candidate_id} — VERSE optical proof</title>
  <desc id="{candidate_id}-optical-desc">Exploratory optical correction of the existing {candidate_id} VERSE wordmark. Not approved; no new logo or standalone symbol.</desc>
  <metadata>{metadata_json}</metadata>
  <g id="{candidate_id}-optical-wordmark" aria-label="VERSE" fill="currentColor">
    {SOURCE.render_shapes(variant)}
  </g>
</svg>
'''


def correction_summary(candidate_id: str) -> str:
    p = CORRECTIONS[candidate_id]
    gaps = "/".join(number(float(value)) for value in p["gap_pattern"])
    apex = number(float(p["v_apex_shift"]))
    drive = number(float(p["r_leg_drive"]))
    return (
        f'stem {number(float(p["stem"]))} · gaps {gaps} · '
        f'V {number(float(p["v_width"]))}/apex {apex} · '
        f'R bowl {number(float(p["r_bowl_height"]))}/drive {drive} · '
        f'final E +{number(float(p["extension"]))}'
    )


def render_optical_sheet() -> str:
    width, height = 2440, 1430
    rows: list[str] = []
    for index, candidate_id in enumerate(TARGET_IDS):
        y = 190 + index * 390
        original = ORIGINALS[candidate_id]
        proof = PROOFS[candidate_id]
        rows.append(
            f'''  <g id="optical-row-{candidate_id}">
    <text x="56" y="{y + 30}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{candidate_id}</text>
    <text x="56" y="{y + 58}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14">{html.escape(original.family_name)}</text>
    <rect x="300" y="{y}" width="930" height="270" rx="18" fill="{WHITE}" stroke="#D7DCE5"/>
    <text x="326" y="{y + 32}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="14" font-weight="700">SOURCE · UNCHANGED</text>
    {mark_group(original, 335, y + 45, 860, MIDNIGHT)}
    <rect x="1260" y="{y}" width="1120" height="270" rx="18" fill="{MIDNIGHT}"/>
    <text x="1286" y="{y + 32}" fill="{WHITE}" opacity="0.68" font-family="Arial, sans-serif" font-size="14" font-weight="700">OPTICAL PROOF · SAME CANDIDATE ID</text>
    {mark_group(proof, 1390, y + 45, 860, WHITE)}
    <line x1="300" y1="{y + 300}" x2="2380" y2="{y + 300}" stroke="#CDD3DD"/>
    <text x="300" y="{y + 334}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="16" font-weight="700">Reviewed adjustment</text>
    <text x="484" y="{y + 334}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">{html.escape(correction_summary(candidate_id))}</text>
    <text x="300" y="{y + 360}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="13">S-specific parameters and the family-defining concept are unchanged. This is review evidence, not a new proposal.</text>
  </g>'''
        )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">OPTICAL CORRECTION · TOP THREE</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Original geometry versus controlled optical proof · source SVGs remain unchanged</text>
{status_banner(width)}
{chr(10).join(rows)}'''
    return svg_document(
        "VERSE top-three optical correction sheet",
        "Exploratory, not approved comparison of the unchanged originals and optical proofs for OVW-F01-06, OVW-F05-03, and OVW-F03-04.",
        width,
        height,
        body,
    )


def render_size_sheet() -> str:
    width = 2600
    row_specs: list[tuple[int, int, int]] = []
    cursor = 190
    for size in SIZES:
        row_height = max(160, int(3 * (size * 0.24 + 30) + 48))
        row_specs.append((size, cursor, row_height))
        cursor += row_height + 20
    height = cursor + 50
    rows: list[str] = []
    for size, y, row_height in row_specs:
        panel_height = row_height - 12
        rows.append(
            f'''  <g id="size-{size}">
    <text x="48" y="{y + 32}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{size}px</text>
    <text x="48" y="{y + 56}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12">cap {number(size * 0.16)}px</text>
    <rect x="170" y="{y}" width="1160" height="{panel_height}" rx="14" fill="{WHITE}" stroke="#D7DCE5"/>
    <rect x="1370" y="{y}" width="1160" height="{panel_height}" rx="14" fill="{MIDNIGHT}"/>
    <text x="190" y="{y + 25}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="12" font-weight="700">LIGHT · ACTUAL {size}px VIEWBOX WIDTH</text>
    <text x="1390" y="{y + 25}" fill="{WHITE}" opacity="0.62" font-family="Arial, sans-serif" font-size="12" font-weight="700">DARK · ACTUAL {size}px VIEWBOX WIDTH</text>'''
        )
        item_step = size * 0.24 + 30
        for index, candidate_id in enumerate(TARGET_IDS):
            item_y = y + 31 + index * item_step
            label_y = item_y + max(16, size * 0.12)
            light_x = 190
            dark_x = 1390
            mark_x_light = 300
            mark_x_dark = 1500
            rows.append(
                f'''    <text x="{light_x}" y="{number(label_y)}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="10">{candidate_id}</text>
    {mark_group(PROOFS[candidate_id], mark_x_light, item_y, size, MIDNIGHT)}
    <text x="{dark_x}" y="{number(label_y)}" fill="{WHITE}" opacity="0.56" font-family="Arial, sans-serif" font-size="10">{candidate_id}</text>
    {mark_group(PROOFS[candidate_id], mark_x_dark, item_y, size, WHITE)}'''
            )
        rows.append("  </g>")
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">SIZE LEGIBILITY · TRUE WIDTH COMPARISON</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">Width is measured against the canonical 1000 × 240 viewBox; visible cap height = 0.16 × width.</text>
{status_banner(width)}
{chr(10).join(rows)}'''
    return svg_document(
        "VERSE top-three size legibility comparison",
        "Exploratory, not approved optical proofs shown at actual 16, 24, 32, 48, 64, 96, 256, and 1024 pixel viewBox widths on light and dark backgrounds.",
        width,
        height,
        body,
    )


def digital_context_art(variant: Any, context: str, x: int, y: int, width: int, height: int) -> str:
    """Render one restrained device/platform context with embedded wordmark geometry."""

    art: list[str] = [f'<g aria-label="{html.escape(context)} context">']
    if context == "GitHub":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#FFFFFF" stroke="#D0D7DE"/>',
                f'<rect x="{x}" y="{y}" width="{width}" height="36" rx="10" fill="#F6F8FA"/>',
                f'<circle cx="{x + 38}" cy="{y + 78}" r="18" fill="{MIDNIGHT}"/>',
                mark_group(variant, x + 24, y + 74, 28, WHITE),
                f'<text x="{x + 68}" y="{y + 76}" fill="#1F2328" font-family="Arial, sans-serif" font-size="14" font-weight="700">VERSE / next-verse</text>',
                f'<rect x="{x + 68}" y="{y + 90}" width="190" height="8" rx="4" fill="#D8DEE4"/>',
                f'<rect x="{x + 24}" y="{y + 126}" width="{width - 48}" height="72" rx="8" fill="#F6F8FA" stroke="#D8DEE4"/>',
                mark_group(variant, x + 42, y + 130, 140, MIDNIGHT),
                f'<text x="{x + 202}" y="{y + 158}" fill="#57606A" font-family="Arial, sans-serif" font-size="11">Organization header · 140px</text>',
            ]
        )
    elif context == "X":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#000000"/>',
                f'<rect x="{x + 24}" y="{y + 28}" width="{width - 48}" height="76" rx="8" fill="#111111" stroke="#2F3336"/>',
                f'<circle cx="{x + 58}" cy="{y + 66}" r="23" fill="#FFFFFF"/>',
                mark_group(variant, x + 39, y + 61.5, 38, MIDNIGHT),
                f'<text x="{x + 94}" y="{y + 62}" fill="#E7E9EA" font-family="Arial, sans-serif" font-size="14" font-weight="700">VERSE</text>',
                f'<text x="{x + 94}" y="{y + 82}" fill="#71767B" font-family="Arial, sans-serif" font-size="11">@verse</text>',
                f'<rect x="{x + 24}" y="{y + 122}" width="{width - 48}" height="72" rx="8" fill="#080808" stroke="#2F3336"/>',
                mark_group(variant, x + 42, y + 128, 160, WHITE),
                f'<text x="{x + 222}" y="{y + 159}" fill="#71767B" font-family="Arial, sans-serif" font-size="11">Cover / header · 160px</text>',
            ]
        )
    elif context == "LinkedIn":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#F4F2EE"/>',
                f'<rect x="{x}" y="{y}" width="{width}" height="38" rx="10" fill="#FFFFFF"/>',
                f'<rect x="{x + 24}" y="{y + 58}" width="{width - 48}" height="134" rx="8" fill="#FFFFFF" stroke="#D6D3CE"/>',
                f'<rect x="{x + 24}" y="{y + 58}" width="{width - 48}" height="54" rx="8" fill="{MIDNIGHT}"/>',
                mark_group(variant, x + 42, y + 64, 140, WHITE),
                f'<circle cx="{x + 62}" cy="{y + 145}" r="25" fill="{MIDNIGHT}"/>',
                mark_group(variant, x + 41, y + 140, 42, WHITE),
                f'<text x="{x + 102}" y="{y + 141}" fill="#191919" font-family="Arial, sans-serif" font-size="14" font-weight="700">VERSE</text>',
                f'<text x="{x + 102}" y="{y + 163}" fill="#666666" font-family="Arial, sans-serif" font-size="11">Cover + company avatar · full wordmark</text>',
            ]
        )
    elif context == "Website Header":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#FFFFFF" stroke="#D7DCE5"/>',
                f'<rect x="{x}" y="{y}" width="{width}" height="70" rx="10" fill="#FFFFFF"/>',
                mark_group(variant, x + 24, y + 18, 180, MIDNIGHT),
                f'<text x="{x + width - 168}" y="{y + 42}" fill="#4D5565" font-family="Arial, sans-serif" font-size="11">ABOUT　WORK　CONTACT</text>',
                f'<line x1="{x}" y1="{y + 70}" x2="{x + width}" y2="{y + 70}" stroke="#E4E7EC"/>',
                f'<text x="{x + 24}" y="{y + 118}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="20" font-weight="700">Build the Next Verse.</text>',
                f'<rect x="{x + 24}" y="{y + 138}" width="260" height="9" rx="4" fill="#D9DEE7"/>',
                f'<rect x="{x + 24}" y="{y + 158}" width="210" height="9" rx="4" fill="#E5E8EE"/>',
            ]
        )
    elif context == "Favicon":
        icon_x, icon_y = x + 38, y + 74
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#F6F7F9" stroke="#D7DCE5"/>',
                f'<rect x="{x + 20}" y="{y + 24}" width="{width - 40}" height="50" rx="9" fill="#FFFFFF" stroke="#D7DCE5"/>',
                f'<rect x="{icon_x}" y="{icon_y - 34}" width="16" height="16" fill="#FFFFFF" stroke="#B9C0CC"/>',
                mark_group(variant, icon_x, icon_y - 27.92, 16, MIDNIGHT),
                f'<text x="{x + 66}" y="{y + 52}" fill="#343A46" font-family="Arial, sans-serif" font-size="12">VERSE — browser tab</text>',
                f'<text x="{x + 24}" y="{y + 112}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">16 × 16 favicon</text>',
                f'<text x="{x + 24}" y="{y + 136}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="11">Full wordmark retained; failure is intentionally visible.</text>',
                f'<rect x="{x + 24}" y="{y + 154}" width="16" height="16" fill="#FFFFFF" stroke="#9DA6B5"/>',
                mark_group(variant, x + 24, y + 160.08, 16, MIDNIGHT),
            ]
        )
    elif context == "iPhone":
        icon_x, icon_y = x + 66, y + 76
        art.extend(
            [
                f'<rect x="{x + 130}" y="{y + 8}" width="154" height="210" rx="30" fill="#16181D"/>',
                f'<rect x="{x + 138}" y="{y + 18}" width="138" height="190" rx="23" fill="#E9EDF4"/>',
                f'<rect x="{icon_x + 85}" y="{icon_y - 36}" width="60" height="60" rx="14" fill="{MIDNIGHT}"/>',
                mark_group(variant, icon_x + 89, icon_y - 11, 52, WHITE),
                f'<text x="{icon_x + 102}" y="{icon_y + 42}" fill="#343A46" font-family="Arial, sans-serif" font-size="9">VERSE</text>',
                f'<circle cx="{x + 207}" cy="{y + 194}" r="3" fill="#AEB5C0"/>',
            ]
        )
    elif context == "Android":
        art.extend(
            [
                f'<rect x="{x + 130}" y="{y + 8}" width="154" height="210" rx="22" fill="#292C33"/>',
                f'<rect x="{x + 138}" y="{y + 18}" width="138" height="190" rx="15" fill="#E6ECE9"/>',
                f'<circle cx="{x + 207}" cy="{y + 88}" r="34" fill="{MIDNIGHT}"/>',
                mark_group(variant, x + 181, y + 81.8, 52, WHITE),
                f'<text x="{x + 193}" y="{y + 138}" fill="#343A46" font-family="Arial, sans-serif" font-size="9">VERSE</text>',
                f'<rect x="{x + 188}" y="{y + 197}" width="38" height="3" rx="1.5" fill="#959DA9"/>',
            ]
        )
    elif context == "MacBook":
        art.extend(
            [
                f'<rect x="{x + 58}" y="{y + 20}" width="{width - 116}" height="166" rx="10" fill="#15171C"/>',
                f'<rect x="{x + 66}" y="{y + 30}" width="{width - 132}" height="146" fill="#FFFFFF"/>',
                mark_group(variant, x + 85, y + 47, 140, MIDNIGHT),
                f'<line x1="{x + 66}" y1="{y + 84}" x2="{x + width - 66}" y2="{y + 84}" stroke="#E2E6EC"/>',
                f'<text x="{x + 86}" y="{y + 116}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="16" font-weight="700">Build the Next Verse.</text>',
                f'<polygon points="{x + 28},{y + 186} {x + width - 28},{y + 186} {x + width - 2},{y + 207} {x + 2},{y + 207}" fill="#B8BEC7"/>',
            ]
        )
    elif context == "Keynote":
        slide_width = 360
        slide_height = slide_width * 0.5625
        slide_x = x + (width - slide_width) / 2
        art.extend(
            [
                f'<rect x="{number(slide_x)}" y="{y - 3}" width="{slide_width}" height="{number(slide_height)}" rx="4" fill="{MIDNIGHT}"/>',
                mark_group(variant, slide_x + 30, y + 36, 300, WHITE),
                f'<text x="{x + width / 2}" y="{y + 123}" fill="{WHITE}" opacity="0.72" text-anchor="middle" font-family="Arial, sans-serif" font-size="13">Build the Next Verse.</text>',
            ]
        )
    else:
        raise ValueError(f"unknown digital context: {context}")
    art.append("</g>")
    return "\n    ".join(art)


def render_digital_sheet() -> str:
    width = 1740
    card_width, card_height, gap = 520, 250, 24
    block_height = 3 * (card_height + gap) + 78
    height = 180 + len(TARGET_IDS) * block_height + 30
    groups: list[str] = []
    for candidate_index, candidate_id in enumerate(TARGET_IDS):
        block_y = 174 + candidate_index * block_height
        groups.append(
            f'''  <text x="60" y="{block_y + 30}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{candidate_id}</text>
  <text x="{width - 60}" y="{block_y + 30}" fill="{MUTED}" text-anchor="end" font-family="Arial, sans-serif" font-size="13">optical proof · full wordmark only</text>'''
        )
        for index, context in enumerate(DIGITAL_CONTEXTS):
            column, row = index % 3, index // 3
            x = 60 + column * (card_width + gap)
            y = block_y + 52 + row * (card_height + gap)
            groups.append(
                f'''  <g id="digital-{candidate_id}-{index}">
    <rect x="{x}" y="{y}" width="{card_width}" height="{card_height}" rx="16" fill="#FFFFFF" stroke="#D7DCE5"/>
    <text x="{x + 18}" y="{y + 27}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">{html.escape(context)}</text>
    {digital_context_art(PROOFS[candidate_id], context, x + 18, y + 38, card_width - 36, card_height - 54)}
  </g>'''
            )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">DIGITAL CONTEXT STRESS TEST</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">The same full wordmark is used everywhere, including favicon and app icons; no rescue symbol is introduced.</text>
{status_banner(width)}
{chr(10).join(groups)}'''
    return svg_document(
        "VERSE top-three digital context stress test",
        "Exploratory, not approved full-wordmark mockups for GitHub, X, LinkedIn, website header, favicon, iPhone, Android, MacBook, and Keynote.",
        width,
        height,
        body,
    )


def physical_context_art(variant: Any, context: str, x: int, y: int, width: int, height: int) -> str:
    """Render one production-oriented physical context with embedded geometry."""

    art: list[str] = [f'<g aria-label="{html.escape(context)} context">']
    if context == "T-shirt":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#E8EAEE"/>',
                f'<path d="M {x + 120} {y + 52} L {x + 178} {y + 20} Q {x + width / 2} {y + 62} {x + width - 178} {y + 20} L {x + width - 120} {y + 52} L {x + width - 150} {y + 105} L {x + width - 178} {y + 90} L {x + width - 170} {y + height - 18} L {x + 170} {y + height - 18} L {x + 178} {y + 90} L {x + 150} {y + 105} Z" fill="{MIDNIGHT}"/>',
                f'<path d="M {x + width / 2 - 36} {y + 32} Q {x + width / 2} {y + 66} {x + width / 2 + 36} {y + 32}" fill="none" stroke="#333A48" stroke-width="8"/>',
                mark_group(variant, x + width / 2 - 105, y + 112, 210, WHITE),
                f'<text x="{x + 18}" y="{y + height - 10}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="10">1-color chest print · 210-unit application</text>',
            ]
        )
    elif context == "Business card":
        card_w, card_h = 360, 204
        card_x, card_y = x + (width - card_w) / 2, y + 28
        art.extend(
            [
                f'<rect x="{number(card_x + 9)}" y="{card_y + 10}" width="{card_w}" height="{card_h}" rx="8" fill="#C9CFD9" opacity="0.55"/>',
                f'<rect x="{number(card_x)}" y="{card_y}" width="{card_w}" height="{card_h}" rx="8" fill="{WHITE}" stroke="#CCD2DC"/>',
                mark_group(variant, card_x + 24, card_y + 30, 210, MIDNIGHT),
                f'<text x="{number(card_x + 24)}" y="{card_y + 118}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="13" font-weight="700">Name Surname</text>',
                f'<text x="{number(card_x + 24)}" y="{card_y + 139}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="10">Role · VERSE</text>',
                f'<text x="{number(card_x + 24)}" y="{card_y + 172}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="9">verse.example</text>',
            ]
        )
    elif context == "Print":
        paper_w, paper_h = 250, 272
        paper_x = x + (width - paper_w) / 2
        art.extend(
            [
                f'<rect x="{number(paper_x + 8)}" y="{y + 14}" width="{paper_w}" height="{paper_h}" fill="#C6CCD5" opacity="0.5"/>',
                f'<rect x="{number(paper_x)}" y="{y + 6}" width="{paper_w}" height="{paper_h}" fill="{WHITE}" stroke="#CDD2DB"/>',
                mark_group(variant, paper_x + 20, y + 34, 210, MIDNIGHT),
                f'<text x="{number(paper_x + 20)}" y="{y + 116}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="20" font-weight="700">Build the</text>',
                f'<text x="{number(paper_x + 20)}" y="{y + 140}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="20" font-weight="700">Next Verse.</text>',
                f'<line x1="{number(paper_x + 20)}" y1="{y + 164}" x2="{number(paper_x + 230)}" y2="{y + 164}" stroke="#D8DDE5"/>',
                f'<rect x="{number(paper_x + 20)}" y="{y + 184}" width="180" height="7" rx="3" fill="#D8DDE5"/>',
                f'<rect x="{number(paper_x + 20)}" y="{y + 202}" width="155" height="7" rx="3" fill="#E4E7EC"/>',
            ]
        )
    elif context == "Embroidery":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#D8D2C5"/>',
                f'<path d="M {x} {y + 26} H {x + width} M {x} {y + 54} H {x + width} M {x} {y + 82} H {x + width} M {x} {y + 110} H {x + width} M {x} {y + 138} H {x + width} M {x} {y + 166} H {x + width} M {x} {y + 194} H {x + width}" stroke="#C5BDAE" stroke-width="1" stroke-dasharray="3 5"/>',
                mark_group(variant, x + 72, y + 74, 340, "#202630"),
                mark_group(variant, x + 72.8, y + 74.8, 340, "#F5F1E9", opacity=0.12),
                f'<text x="{x + 18}" y="{y + height - 14}" fill="#686052" font-family="Arial, sans-serif" font-size="10">Thread simulation · single color · fine counters under stress</text>',
            ]
        )
    elif context == "Laser engraving":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#B7BDC5"/>',
                f'<path d="M {x + 10} {y + 20} H {x + width - 10} M {x + 10} {y + 48} H {x + width - 10} M {x + 10} {y + 76} H {x + width - 10} M {x + 10} {y + 104} H {x + width - 10} M {x + 10} {y + 132} H {x + width - 10} M {x + 10} {y + 160} H {x + width - 10} M {x + 10} {y + 188} H {x + width - 10}" stroke="#C9CED4" stroke-width="1"/>',
                mark_group(variant, x + 62, y + 72, 360, "#525963"),
                f'<text x="{x + 18}" y="{y + height - 14}" fill="#4B515B" font-family="Arial, sans-serif" font-size="10">Anodized metal · shallow monochrome engraving</text>',
            ]
        )
    elif context == "Signage":
        art.extend(
            [
                f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="#DADDE2"/>',
                f'<rect x="{x + 30}" y="{y + 24}" width="{width - 60}" height="{height - 62}" fill="#F4F2ED" stroke="#C5C8CE"/>',
                f'<rect x="{x + 46}" y="{y + 40}" width="{width - 92}" height="{height - 96}" fill="#E8E5DE"/>',
                mark_group(variant, x + 72, y + 86, 340, MIDNIGHT),
                f'<line x1="{x + 52}" y1="{y + height - 55}" x2="{x + width - 52}" y2="{y + height - 55}" stroke="#BABDC4"/>',
                f'<text x="{x + 18}" y="{y + height - 14}" fill="{MUTED}" font-family="Arial, sans-serif" font-size="10">Facade sign · single-color cut lettering</text>',
            ]
        )
    else:
        raise ValueError(f"unknown physical context: {context}")
    art.append("</g>")
    return "\n    ".join(art)


def render_physical_sheet() -> str:
    width = 1740
    card_width, card_height, gap = 520, 330, 24
    block_height = 2 * (card_height + gap) + 78
    height = 180 + len(TARGET_IDS) * block_height + 30
    groups: list[str] = []
    for candidate_index, candidate_id in enumerate(TARGET_IDS):
        block_y = 174 + candidate_index * block_height
        groups.append(
            f'''  <text x="60" y="{block_y + 30}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="25" font-weight="700">{candidate_id}</text>
  <text x="{width - 60}" y="{block_y + 30}" fill="{MUTED}" text-anchor="end" font-family="Arial, sans-serif" font-size="13">single-color production stress · optical proof</text>'''
        )
        for index, context in enumerate(PHYSICAL_CONTEXTS):
            column, row = index % 3, index // 3
            x = 60 + column * (card_width + gap)
            y = block_y + 52 + row * (card_height + gap)
            groups.append(
                f'''  <g id="physical-{candidate_id}-{index}">
    <rect x="{x}" y="{y}" width="{card_width}" height="{card_height}" rx="16" fill="#FFFFFF" stroke="#D7DCE5"/>
    <text x="{x + 18}" y="{y + 27}" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="14" font-weight="700">{html.escape(context)}</text>
    {physical_context_art(PROOFS[candidate_id], context, x + 18, y + 38, card_width - 36, card_height - 54)}
  </g>'''
            )
    body = f'''  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <text x="48" y="58" fill="{MIDNIGHT}" font-family="Arial, sans-serif" font-size="34" font-weight="700">PHYSICAL PRODUCTION STRESS TEST</text>
  <text x="48" y="88" fill="{MUTED}" font-family="Arial, sans-serif" font-size="16">T-shirt, card, print, embroidery, engraving, and signage · monochrome geometry without effects as a crutch</text>
{status_banner(width)}
{chr(10).join(groups)}'''
    return svg_document(
        "VERSE top-three physical context stress test",
        "Exploratory, not approved single-color full-wordmark mockups for T-shirt, business card, print, embroidery, laser engraving, and signage.",
        width,
        height,
        body,
    )


def expected_outputs() -> dict[Path, str]:
    outputs = {
        PROOFS_DIR / f"{candidate_id}.svg": render_proof_svg(candidate_id)
        for candidate_id in TARGET_IDS
    }
    outputs.update(
        {
            ROOT / "optical-correction-sheet.svg": render_optical_sheet(),
            ROOT / "size-legibility.svg": render_size_sheet(),
            ROOT / "digital-contexts.svg": render_digital_sheet(),
            ROOT / "physical-contexts.svg": render_physical_sheet(),
        }
    )
    return outputs


def validate_correction_scope() -> None:
    if set(CORRECTIONS) != set(TARGET_IDS):
        raise ValueError("correction map must contain exactly the reviewed top three")
    if set(ORIGINALS) != set(TARGET_IDS):
        raise ValueError("source generator does not contain the reviewed top three")
    for candidate_id in TARGET_IDS:
        keys = set(CORRECTIONS[candidate_id])
        if not keys <= ALLOWED_CORRECTION_KEYS:
            raise ValueError(f"{candidate_id} changes forbidden parameters: {sorted(keys - ALLOWED_CORRECTION_KEYS)}")
        original = ORIGINALS[candidate_id]
        proof = PROOFS[candidate_id]
        changed = {key for key in proof.params if proof.params[key] != original.params[key]}
        if changed != keys:
            raise ValueError(f"{candidate_id} correction delta mismatch: {sorted(changed)}")
        for s_key in ("s_width", "s_tension", "s_waist", "s_shear"):
            if proof.params[s_key] != original.params[s_key]:
                raise ValueError(f"{candidate_id} changes protected S geometry")


def parse_svg_text(path: Path, source: str) -> ET.Element:
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        raise ValueError(f"invalid SVG XML: {path}: {exc}") from exc
    if root.tag != f"{{{SVG_NS}}}svg" or not root.attrib.get("viewBox"):
        raise ValueError(f"invalid SVG root or viewBox: {path}")
    title = root.find(f"{{{SVG_NS}}}title")
    desc = root.find(f"{{{SVG_NS}}}desc")
    if title is None or not (title.text or "").strip() or desc is None or not (desc.text or "").strip():
        raise ValueError(f"missing accessible title/desc: {path}")
    combined = f"{title.text} {desc.text}".lower()
    if "exploratory" not in combined or "not approved" not in combined:
        raise ValueError(f"missing exploratory/not-approved status in title/desc: {path}")
    ids = set(re.findall(r"OVW-F\d{2}-\d{2}", source))
    if not ids <= set(TARGET_IDS):
        raise ValueError(f"out-of-scope candidate referenced in {path}: {sorted(ids - set(TARGET_IDS))}")
    if "<image" in source or "<symbol" in source:
        raise ValueError(f"external imagery or symbol indirection found in {path}")
    return root


def validate_labels(outputs: dict[Path, str]) -> None:
    size_source = outputs[ROOT / "size-legibility.svg"]
    for size in SIZES:
        for token in (f">{size}px<", f"ACTUAL {size}px VIEWBOX WIDTH"):
            if token not in size_source:
                raise ValueError(f"size proof label missing: {token}")
    digital_source = outputs[ROOT / "digital-contexts.svg"]
    for context in DIGITAL_CONTEXTS:
        if f">{context}<" not in digital_source:
            raise ValueError(f"digital context label missing: {context}")
    physical_source = outputs[ROOT / "physical-contexts.svg"]
    for context in PHYSICAL_CONTEXTS:
        if f">{context}<" not in physical_source:
            raise ValueError(f"physical context label missing: {context}")
    optical_source = outputs[ROOT / "optical-correction-sheet.svg"]
    for token in ("SOURCE · UNCHANGED", "OPTICAL PROOF · SAME CANDIDATE ID"):
        if token not in optical_source:
            raise ValueError(f"optical comparison label missing: {token}")
    for path, source in outputs.items():
        if path.parent == PROOFS_DIR:
            continue
        for candidate_id in TARGET_IDS:
            if candidate_id not in source:
                raise ValueError(f"candidate label missing from {path}: {candidate_id}")


def validate_outputs(outputs: dict[Path, str], *, check_content: bool) -> None:
    validate_correction_scope()
    validate_labels(outputs)
    for path, expected in outputs.items():
        if not path.is_file():
            raise ValueError(f"missing generated file: {path}")
        actual = path.read_text(encoding="utf-8")
        if check_content and actual != expected:
            raise ValueError(f"generated file is stale or manually edited: {path}")
        root = parse_svg_text(path, actual)
        if path.parent == PROOFS_DIR:
            candidate_id = path.stem
            metadata_node = root.find(f"{{{SVG_NS}}}metadata")
            if metadata_node is None or not metadata_node.text:
                raise ValueError(f"proof metadata missing: {path}")
            metadata = json.loads(metadata_node.text)
            if metadata.get("candidateId") != candidate_id:
                raise ValueError(f"proof candidate ID mismatch: {path}")
            if metadata.get("corrections") != CORRECTIONS[candidate_id]:
                raise ValueError(f"proof correction metadata mismatch: {path}")
            expected_hash = shape_hash(PROOFS[candidate_id])
            if metadata.get("shapeHash") != expected_hash or root.attrib.get("data-shape-hash") != expected_hash:
                raise ValueError(f"proof geometry hash mismatch: {path}")
            geometry = root.find(f"{{{SVG_NS}}}g")
            if geometry is None or geometry.attrib.get("id") != f"{candidate_id}-optical-wordmark":
                raise ValueError(f"proof geometry group missing: {path}")


def write_outputs(outputs: dict[Path, str]) -> None:
    for path, source in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify XML, labels, metadata, geometry hashes, and exact generated content without rewriting",
    )
    args = parser.parse_args()
    outputs = expected_outputs()
    if not args.check:
        write_outputs(outputs)
    validate_outputs(outputs, check_content=True)
    action = "Validated" if args.check else "Generated and validated"
    print(f"{action} {len(outputs)} stress-test SVGs for {', '.join(TARGET_IDS)} in {ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
