#!/usr/bin/env python3
"""Generate 100 dependency-free Open Verse wordmark studies.

The letterforms are constructed from SVG paths and primitives. No font file,
system font, or converted typeface is used for the VERSE artwork. The script is
deterministic so a reviewed parameter set always produces the same output.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parent
VARIANTS_DIR = ROOT / "variants"
CONTACT_SHEET = ROOT / "contact-sheet.svg"
SMALL_SIZE_SHEET = ROOT / "small-size-sheet.svg"
SHORTLIST_SHEET = ROOT / "shortlist-sheet.svg"
MANIFEST = ROOT / "manifest.json"
CATALOG = ROOT / "catalog.md"

SHORTLIST_IDS = (
    "OVW-F01-04",
    "OVW-F01-06",
    "OVW-F01-08",
    "OVW-F02-06",
    "OVW-F03-04",
    "OVW-F04-05",
    "OVW-F05-03",
    "OVW-F05-06",
    "OVW-F06-05",
    "OVW-F08-04",
    "OVW-F09-05",
    "OVW-F10-05",
)
TOP_THREE_IDS = ("OVW-F01-06", "OVW-F05-03", "OVW-F03-04")

VIEWBOX_WIDTH = 1000
VIEWBOX_HEIGHT = 240
CAP_HEIGHT = 160
BASELINE_Y = 200
MIDNIGHT = "#070A12"
WHITE = "#FFFFFF"
SVG_NS = "http://www.w3.org/2000/svg"


@dataclass(frozen=True)
class Variant:
    """One deliberately parameterized wordmark study."""

    number: int
    family_code: str
    family_name: str
    family_name_ja: str
    intent: str
    params: dict[str, Any]

    @property
    def id(self) -> str:
        family = (self.number - 1) // 10 + 1
        study = (self.number - 1) % 10 + 1
        return f"OVW-F{family:02d}-{study:02d}"

    @property
    def filename(self) -> str:
        return f"{self.id}.svg"


COMMON: dict[str, Any] = {
    "stem": 24,
    "tracking": 27,
    "v_width": 128,
    "v_apex_shift": 0,
    "e_width": 112,
    "e_middle_ratio": 0.76,
    "r_width": 128,
    "r_bowl_height": 86,
    "r_leg_drive": 0,
    "r_style": "curve",
    "r_open_gap": 0,
    "s_width": 122,
    "s_tension": 1.0,
    "s_waist": 0,
    "s_shear": 0,
    "terminal": "square",
    "cut": 0,
    "continuation_arm": "middle",
    "continuation_mode": "connected",
    "extension": 32,
    "continuation_gap": 9,
    "continuation_terminal": None,
    "final_e_top_ratio": 1.0,
    "final_e_bottom_ratio": 1.0,
    "pair_links": False,
    "gap_pattern": None,
}


def merged(**updates: Any) -> dict[str, Any]:
    params = dict(COMMON)
    params.update(updates)
    return params


def build_variants() -> list[Variant]:
    """Return ten families of ten studies, ordered from broad to specific."""

    variants: list[Variant] = []

    def add_family(
        code: str,
        name: str,
        name_ja: str,
        intent: str,
        parameter_sets: Iterable[dict[str, Any]],
    ) -> None:
        sets = list(parameter_sets)
        if len(sets) != 10:
            raise ValueError(f"{code} must contain exactly ten studies")
        for params in sets:
            variants.append(
                Variant(
                    number=len(variants) + 1,
                    family_code=code,
                    family_name=name,
                    family_name_ja=name_ja,
                    intent=intent,
                    params=params,
                )
            )

    add_family(
        "F01",
        "Final-E Next Arm",
        "最終Eの次の腕",
        "最終Eの中線を静かに先へ伸ばし、語の可読性を保ったまま継続を示す。",
        [
            merged(extension=14 + i * 5, e_middle_ratio=0.72 + i * 0.008, tracking=28 - i // 4)
            for i in range(10)
        ],
    )

    add_family(
        "F02",
        "E Open Frame",
        "Eの開いたフレーム",
        "最終Eの上辺と中線の比率を動かし、閉じた箱ではなく次へ開くフレームとして検証する。",
        [
            merged(
                continuation_arm="middle",
                extension=12 + i * 2,
                tracking=26,
                e_middle_ratio=0.73 + (i % 3) * 0.02,
                final_e_top_ratio=0.72 + i * 0.025,
                final_e_bottom_ratio=0.96 - i * 0.018,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F03",
        "Expanding Cadence",
        "広がる韻律",
        "語末へ向けて文字間の呼吸を広げ、一節が次へ展開する時間感覚をつくる。",
        [
            merged(
                gap_pattern=[14 + i, 17 + i * 1.4, 20 + i * 1.8, 24 + i * 2.2],
                extension=18 + i * 4,
                stem=22 + (i % 4),
                r_leg_drive=-3 + i * 0.8,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F04",
        "Forward Terminal Cuts",
        "前進する終端面",
        "斜めの切断面で水平線に推進力を与え、矢印を描かずに前進を感じさせる。",
        [
            merged(
                continuation_mode="connected",
                terminal="cut",
                cut=3 + i,
                extension=20 + i * 4,
                e_middle_ratio=0.73 + (i % 4) * 0.015,
                tracking=25 + (i % 2) * 2,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F05",
        "Human Joints",
        "人間的な接合部",
        "丸い接点と抑えた線幅で、幾何学的な精度の中に人間的な温度を残す。",
        [
            merged(
                terminal="round",
                cut=0,
                r_style="curve",
                r_leg_drive=-2 + i,
                v_width=122 + i * 2,
                v_apex_shift=-5 + i,
                extension=24 + (i % 5) * 5,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F06",
        "Open R",
        "開いたR",
        "Rのボウルと脚の接続を軽く保ち、閉鎖感を減らしながら信頼できる骨格を探る。",
        [
            merged(
                terminal="square",
                stem=22 + (i % 3),
                r_bowl_height=76 + i * 3,
                r_open_gap=4 + i * 2,
                r_leg_drive=-5 + i,
                extension=26,
                tracking=26,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F07",
        "Linked Pairs",
        "対になる接続",
        "VEとRSを近づける韻律で文字同士の協働をつくり、単語全体の結束を比較する。",
        [
            merged(
                gap_pattern=[10 + i, 25 + i, 10 + i * 0.8, 25 + i * 1.2],
                pair_links=True,
                stem=21 + (i % 4),
                extension=28,
            )
            for i in range(10)
        ],
    )

    add_family(
        "F08",
        "Single Horizon Cut",
        "一本の地平線",
        "最終Eの中線だけに切断と継続を集中させ、一つの記憶点へ造形を絞る。",
        [
            merged(
                terminal="square",
                continuation_terminal="cut",
                cut=2 + i,
                e_middle_ratio=0.70 + i * 0.018,
                continuation_gap=4 + i,
                continuation_mode="detached" if i >= 5 else "connected",
                extension=22 + i * 3,
            )
            for i in range(10)
        ],
    )

    cadence_patterns = [
        [14, 18, 14, 18],
        [16, 16, 20, 16],
        [18, 22, 18, 22],
        [20, 16, 24, 18],
        [22, 22, 22, 22],
        [24, 20, 28, 20],
        [26, 30, 22, 28],
        [28, 24, 32, 24],
        [32, 28, 34, 30],
        [36, 32, 38, 34],
    ]
    add_family(
        "F09",
        "Agency V",
        "意志を持つV",
        "Vの幅と頂点の重心を調整し、人が自ら次の一節を選ぶ主体性を語頭に置く。",
        [
            merged(
                gap_pattern=None,
                extension=24 + i * 3,
                v_width=112 + i * 5,
                v_apex_shift=-14 + i * 3,
                s_width=118 + (i % 4) * 3,
            )
            for i, pattern in enumerate(cadence_patterns)
        ],
    )

    add_family(
        "F10",
        "Turning S",
        "転回するS",
        "Sの張力と切り返しを主変数にし、静止した文字列へ人の判断と方向転換を埋め込む。",
        [
            merged(
                extension=30,
                s_tension=0.76 + i * 0.06,
                s_waist=-12 + i * 2.7,
                s_shear=-9 + i * 2,
            )
            for i in range(10)
        ],
    )

    if len(variants) != 100:
        raise AssertionError(f"expected 100 variants, got {len(variants)}")
    return variants


def number(value: float) -> str:
    """Compact, locale-independent SVG number formatting."""

    if abs(value - round(value)) < 1e-7:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def rect(x: float, y: float, width: float, height: float, radius: float = 0) -> str:
    radius_attr = f' rx="{number(radius)}"' if radius > 0 else ""
    return (
        f'<rect x="{number(x)}" y="{number(y)}" width="{number(width)}" '
        f'height="{number(height)}"{radius_attr}/>'
    )


def polygon(points: Iterable[tuple[float, float]]) -> str:
    serialized = " ".join(f"{number(x)},{number(y)}" for x, y in points)
    return f'<polygon points="{serialized}"/>'


def bar(
    x: float,
    y: float,
    width: float,
    height: float,
    terminal: str,
    cut: float,
) -> str:
    if terminal == "round":
        return rect(x, y, width, height, min(height / 2, 14))
    if terminal == "cut" and cut > 0:
        cut = min(cut, width / 4, height * 0.8)
        return polygon(
            [
                (x, y),
                (x + width - cut, y),
                (x + width, y + height / 2),
                (x + width - cut, y + height),
                (x, y + height),
            ]
        )
    return rect(x, y, width, height)


def glyph_v(x: float, y: float, width: float, height: float, params: dict[str, Any]) -> list[str]:
    stem = float(params["stem"])
    apex_x = x + width / 2 + float(params["v_apex_shift"])
    terminal = params["terminal"]
    if terminal == "round":
        d = (
            f"M {number(x + stem / 2)} {number(y + stem / 2)} "
            f"L {number(apex_x)} {number(y + height - stem / 4)} "
            f"L {number(x + width - stem / 2)} {number(y + stem / 2)}"
        )
        return [
            f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{number(stem)}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        ]
    left = polygon(
        [
            (x, y),
            (x + stem, y),
            (apex_x + stem / 2, y + height),
            (apex_x - stem / 2, y + height),
        ]
    )
    right = polygon(
        [
            (x + width - stem, y),
            (x + width, y),
            (apex_x + stem / 2, y + height),
            (apex_x - stem / 2, y + height),
        ]
    )
    return [left, right]


def glyph_e(
    x: float,
    y: float,
    width: float,
    height: float,
    params: dict[str, Any],
    final: bool = False,
) -> tuple[list[str], float]:
    stem = float(params["stem"])
    terminal = params["terminal"]
    cut = float(params["cut"])
    radius = min(stem / 2, 12) if terminal == "round" else 0
    shapes = [rect(x, y, stem, height, radius)]
    lengths = {
        "top": width * (float(params["final_e_top_ratio"]) if final else 1.0),
        "middle": width * float(params["e_middle_ratio"]),
        "bottom": width * (float(params["final_e_bottom_ratio"]) if final else 1.0),
    }
    positions = {
        "top": y,
        "middle": y + height / 2 - stem / 2,
        "bottom": y + height - stem,
    }
    extra_bound = 0.0
    for arm in ("top", "middle", "bottom"):
        base_length = lengths[arm]
        arm_y = positions[arm]
        is_continuation = final and arm == params["continuation_arm"]
        continuation_terminal = params.get("continuation_terminal") or terminal
        if is_continuation and params["continuation_mode"] == "connected":
            arm_length = base_length + float(params["extension"])
            shapes.append(bar(x, arm_y, arm_length, stem, continuation_terminal, cut))
            extra_bound = max(extra_bound, arm_length - width)
        else:
            shapes.append(bar(x, arm_y, base_length, stem, terminal, cut))
            if is_continuation:
                gap = float(params["continuation_gap"])
                extension = float(params["extension"])
                continuation_x = x + base_length + gap
                shapes.append(bar(continuation_x, arm_y, extension, stem, continuation_terminal, cut))
                extra_bound = max(extra_bound, base_length + gap + extension - width)
    return shapes, width + extra_bound


def glyph_r(x: float, y: float, width: float, height: float, params: dict[str, Any]) -> list[str]:
    stem = float(params["stem"])
    bowl_height = float(params["r_bowl_height"])
    bowl_height = max(68, min(height * 0.68, bowl_height))
    terminal = params["terminal"]
    radius = min(stem / 2, 12) if terminal == "round" else 0
    shapes = [rect(x, y, stem, height, radius)]
    bowl_width = width * 0.78
    open_gap = float(params.get("r_open_gap", 0))
    if params["r_style"] == "angular":
        lower_start = x + stem + open_gap if open_gap > 0 else x
        shapes.extend(
            [
                bar(x, y, bowl_width, stem, terminal, float(params["cut"])),
                rect(x + bowl_width - stem, y, stem, bowl_height, radius),
                bar(
                    lower_start,
                    y + bowl_height - stem,
                    bowl_width - (lower_start - x),
                    stem,
                    terminal,
                    float(params["cut"]),
                ),
            ]
        )
    else:
        cap = "round" if terminal == "round" else "square"
        join = "round" if terminal == "round" else "miter"
        start_x = x + stem / 2
        end_x = x + bowl_width - stem / 2
        mid_y = y + bowl_height / 2
        d = (
            f"M {number(start_x)} {number(y + stem / 2)} "
            f"H {number(end_x - stem * 0.55)} "
            f"C {number(end_x + stem * 0.35)} {number(y + stem / 2)} "
            f"{number(end_x + stem * 0.35)} {number(mid_y - stem * 0.55)} "
            f"{number(end_x)} {number(mid_y)} "
            f"C {number(end_x + stem * 0.35)} {number(mid_y + stem * 0.55)} "
            f"{number(end_x + stem * 0.35)} {number(y + bowl_height - stem / 2)} "
            f"{number(end_x - stem * 0.55)} {number(y + bowl_height - stem / 2)} "
            f"H {number(start_x + open_gap)}"
        )
        shapes.append(
            f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{number(stem)}" '
            f'stroke-linecap="{cap}" stroke-linejoin="{join}"/>'
        )
    leg_start_x = x + bowl_width * 0.52
    leg_start_y = y + bowl_height - stem * 0.35
    drive = float(params["r_leg_drive"])
    leg_end_x = x + width - stem * 0.22 + drive
    leg_end_x = min(x + width, max(x + width * 0.74, leg_end_x))
    if terminal == "round":
        d = (
            f"M {number(leg_start_x)} {number(leg_start_y)} "
            f"L {number(leg_end_x - stem / 3)} {number(y + height - stem / 3)}"
        )
        shapes.append(
            f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{number(stem)}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        )
    else:
        shapes.append(
            polygon(
                [
                    (leg_start_x - stem * 0.42, leg_start_y),
                    (leg_start_x + stem * 0.42, leg_start_y),
                    (leg_end_x, y + height),
                    (leg_end_x - stem, y + height),
                ]
            )
        )
    return shapes


def glyph_s(x: float, y: float, width: float, height: float, params: dict[str, Any]) -> list[str]:
    stem = float(params["stem"])
    tension = float(params["s_tension"])
    waist = float(params["s_waist"])
    shear = float(params["s_shear"])
    terminal = params["terminal"]
    cap = "round" if terminal == "round" else "square"
    join = "round" if terminal == "round" else "miter"

    top_shift = -shear / 2
    bottom_shift = shear / 2
    top_x = x + width * 0.86 + top_shift
    upper_left_x = x + width * (0.15 - 0.015 * (tension - 1)) + top_shift
    waist_x = x + width * 0.50 + waist * 0.35
    lower_right_x = x + width * (0.88 + 0.012 * (tension - 1)) + bottom_shift
    bottom_x = x + width * 0.12 + bottom_shift
    d = (
        f"M {number(top_x)} {number(y + height * 0.15)} "
        f"C {number(x + width * (0.73 + 0.04 * tension) + top_shift)} {number(y - height * 0.005)} "
        f"{number(x + width * (0.24 - 0.035 * tension) + top_shift)} {number(y + height * 0.005)} "
        f"{number(upper_left_x)} {number(y + height * 0.27)} "
        f"C {number(x + width * 0.06 + top_shift)} {number(y + height * 0.46)} "
        f"{number(x + width * 0.27 + waist * 0.2)} {number(y + height * 0.49)} "
        f"{number(waist_x)} {number(y + height * 0.54)} "
        f"C {number(x + width * 0.78 + waist * 0.18)} {number(y + height * 0.60)} "
        f"{number(x + width * 0.99 + bottom_shift)} {number(y + height * 0.67)} "
        f"{number(lower_right_x)} {number(y + height * 0.81)} "
        f"C {number(x + width * (0.77 + 0.035 * tension) + bottom_shift)} {number(y + height * 0.99)} "
        f"{number(x + width * (0.25 - 0.03 * tension) + bottom_shift)} {number(y + height * 0.99)} "
        f"{number(bottom_x)} {number(y + height * 0.83)}"
    )
    return [
        f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{number(stem)}" '
        f'stroke-linecap="{cap}" stroke-linejoin="{join}"/>'
    ]


def gaps_for(params: dict[str, Any]) -> list[float]:
    pattern = params.get("gap_pattern")
    if pattern is not None:
        if len(pattern) != 4:
            raise ValueError("gap_pattern must have four values")
        return [float(value) for value in pattern]
    return [float(params["tracking"])] * 4


def render_shapes(variant: Variant) -> str:
    """Render the custom VERSE outlines centered in the canonical viewBox."""

    p = variant.params
    widths = [
        float(p["v_width"]),
        float(p["e_width"]),
        float(p["r_width"]),
        float(p["s_width"]),
        float(p["e_width"]),
    ]
    gaps = gaps_for(p)
    final_extra = 0.0
    arm_ratios = {
        "top": float(p["final_e_top_ratio"]),
        "middle": float(p["e_middle_ratio"]),
        "bottom": float(p["final_e_bottom_ratio"]),
    }
    if p["continuation_mode"] == "connected":
        base = widths[-1] * arm_ratios[p["continuation_arm"]]
        final_extra = max(0.0, base + float(p["extension"]) - widths[-1])
    else:
        base = widths[-1] * arm_ratios[p["continuation_arm"]]
        final_extra = max(
            0.0,
            base + float(p["continuation_gap"]) + float(p["extension"]) - widths[-1],
        )
    word_width = sum(widths) + sum(gaps) + final_extra
    x = (VIEWBOX_WIDTH - word_width) / 2
    y = BASELINE_Y - CAP_HEIGHT
    shapes: list[str] = []

    origins = [x]
    for index in range(4):
        origins.append(origins[-1] + widths[index] + gaps[index])

    shapes.extend(glyph_v(origins[0], y, widths[0], CAP_HEIGHT, p))
    e_shapes, _ = glyph_e(origins[1], y, widths[1], CAP_HEIGHT, p)
    shapes.extend(e_shapes)
    shapes.extend(glyph_r(origins[2], y, widths[2], CAP_HEIGHT, p))
    shapes.extend(glyph_s(origins[3], y, widths[3], CAP_HEIGHT, p))
    e_shapes, _ = glyph_e(origins[4], y, widths[4], CAP_HEIGHT, p, final=True)
    shapes.extend(e_shapes)

    if p.get("pair_links"):
        stem = float(p["stem"])
        link_height = max(5.0, stem * 0.28)
        shapes.append(
            rect(
                origins[0] + widths[0] - 1,
                y + stem * 0.36,
                gaps[0] + 2,
                link_height,
                link_height / 2,
            )
        )
        r_end_x = origins[2] + widths[2] - stem * 0.8
        s_end_x = origins[3] + widths[3] * 0.12
        d = (
            f"M {number(r_end_x)} {number(y + CAP_HEIGHT - stem * 0.42)} "
            f"L {number(s_end_x)} {number(y + CAP_HEIGHT * 0.83)}"
        )
        shapes.append(
            f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{number(link_height)}" '
            'stroke-linecap="round"/>'
        )

    return "\n    ".join(shapes)


def description_for(variant: Variant) -> str:
    p = variant.params
    mode = "分離" if p["continuation_mode"] == "detached" else "接続"
    arm = {"top": "上辺", "middle": "中線", "bottom": "下辺"}[p["continuation_arm"]]
    return (
        f"{variant.family_name_ja}ファミリー。最終Eの{arm}を{mode}式で継続させた、"
        f"カスタム大文字VERSEワードマーク案。ID {variant.id}。"
    )


def shape_hash(variant: Variant) -> str:
    """Hash geometry only, excluding IDs and descriptive metadata."""

    return hashlib.sha256(render_shapes(variant).encode("utf-8")).hexdigest()


def render_variant_svg(variant: Variant) -> str:
    title = f"{variant.id} — VERSE Open Verse Wordmark / {variant.family_name}"
    desc = description_for(variant)
    metadata = {
        "id": variant.id,
        "family": variant.family_code,
        "familyName": variant.family_name,
        "intent": variant.intent,
        "word": "VERSE",
        "artwork": "custom SVG paths and primitives; no font dependency",
        "colorways": [MIDNIGHT, WHITE],
        "defaultColor": MIDNIGHT,
        "inverseColor": WHITE,
        "status": "Exploratory",
        "shapeHash": shape_hash(variant),
        "parameters": variant.params,
    }
    metadata_json = html.escape(json.dumps(metadata, ensure_ascii=False, sort_keys=True))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {VIEWBOX_WIDTH} {VIEWBOX_HEIGHT}" role="img"
  aria-labelledby="{variant.id}-title {variant.id}-desc"
  style="color:var(--verse-mark-color, {MIDNIGHT})">
  <title id="{variant.id}-title">{html.escape(title)}</title>
  <desc id="{variant.id}-desc">{html.escape(desc)}</desc>
  <metadata>{metadata_json}</metadata>
  <g id="{variant.id}-wordmark" aria-label="VERSE" fill="currentColor">
    {render_shapes(variant)}
  </g>
</svg>
'''


def render_contact_sheet(variants: list[Variant]) -> str:
    columns = 10
    card_width = 340
    card_height = 140
    gutter = 14
    margin = 40
    header_height = 120
    rows = (len(variants) + columns - 1) // columns
    width = margin * 2 + columns * card_width + (columns - 1) * gutter
    height = header_height + margin + rows * card_height + (rows - 1) * gutter + margin
    cards: list[str] = []
    scale = 0.30

    for index, variant in enumerate(variants):
        column = index % columns
        row = index // columns
        card_x = margin + column * (card_width + gutter)
        card_y = header_height + margin + row * (card_height + gutter)
        dark = (index + row) % 2 == 1
        background = MIDNIGHT if dark else WHITE
        foreground = WHITE if dark else MIDNIGHT
        border = "#1B2233" if dark else "#D8DEE9"
        label = f"{variant.id} · {variant.family_code}"
        family_label = variant.family_name
        artwork_x = card_x + (card_width - VIEWBOX_WIDTH * scale) / 2
        artwork_y = card_y + 42
        cards.append(
            f'''  <g id="sheet-{variant.id}">
    <rect x="{card_x}" y="{card_y}" width="{card_width}" height="{card_height}" rx="12" fill="{background}" stroke="{border}"/>
    <text x="{card_x + 16}" y="{card_y + 22}" fill="{foreground}" font-family="Inter, Arial, sans-serif" font-size="12" font-weight="700" letter-spacing="0.6">{label}</text>
    <text x="{card_x + card_width - 16}" y="{card_y + 22}" fill="{foreground}" opacity="0.64" text-anchor="end" font-family="Inter, Arial, sans-serif" font-size="10">{html.escape(family_label)}</text>
    <g transform="translate({number(artwork_x)} {number(artwork_y)}) scale({number(scale)})" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
  </g>'''
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="sheet-title sheet-desc">
  <title id="sheet-title">Open Verse Wordmark — 100 explorations</title>
  <desc id="sheet-desc">Ten design families with ten custom-drawn uppercase VERSE wordmarks each. Cards alternate Midnight Black and White to test both monochrome colorways.</desc>
  <rect width="{width}" height="{height}" fill="#EEF1F6"/>
  <text x="{margin}" y="58" fill="{MIDNIGHT}" font-family="Inter, Arial, sans-serif" font-size="30" font-weight="700">OPEN VERSE WORDMARK</text>
  <text x="{margin}" y="88" fill="{MIDNIGHT}" opacity="0.68" font-family="Inter, Arial, sans-serif" font-size="15">100 exploratory studies · 10 families × 10 variants · custom SVG geometry · Day Zero</text>
{chr(10).join(cards)}
</svg>
'''


def render_small_size_sheet(variants: list[Variant]) -> str:
    """Render every study at 96 px and 48 px viewBox widths."""

    columns = 10
    card_width = 220
    card_height = 108
    gutter = 12
    margin = 32
    header_height = 104
    rows = (len(variants) + columns - 1) // columns
    width = margin * 2 + columns * card_width + (columns - 1) * gutter
    height = header_height + margin + rows * card_height + (rows - 1) * gutter + margin
    cards: list[str] = []

    for index, variant in enumerate(variants):
        column = index % columns
        row = index // columns
        card_x = margin + column * (card_width + gutter)
        card_y = header_height + margin + row * (card_height + gutter)
        dark = (index + row) % 2 == 1
        background = MIDNIGHT if dark else WHITE
        foreground = WHITE if dark else MIDNIGHT
        border = "#1B2233" if dark else "#D8DEE9"
        cards.append(
            f'''  <g id="small-{variant.id}">
    <rect x="{card_x}" y="{card_y}" width="{card_width}" height="{card_height}" rx="10" fill="{background}" stroke="{border}"/>
    <text x="{card_x + 12}" y="{card_y + 18}" fill="{foreground}" font-family="Inter, Arial, sans-serif" font-size="10" font-weight="700">{variant.id}</text>
    <text x="{card_x + card_width - 12}" y="{card_y + 18}" fill="{foreground}" opacity="0.58" text-anchor="end" font-family="Inter, Arial, sans-serif" font-size="9">96 / 48 px</text>
    <g transform="translate({card_x + 12} {card_y + 22}) scale(0.096)" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
    <g transform="translate({card_x + 12} {card_y + 66}) scale(0.048)" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
  </g>'''
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="small-title small-desc">
  <title id="small-title">Open Verse Wordmark — small-size proof</title>
  <desc id="small-desc">All 100 VERSE wordmark studies shown at 96 and 48 pixel viewBox widths on alternating light and dark surfaces.</desc>
  <rect width="{width}" height="{height}" fill="#EEF1F6"/>
  <text x="{margin}" y="52" fill="{MIDNIGHT}" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="700">SMALL-SIZE PROOF</text>
  <text x="{margin}" y="80" fill="{MIDNIGHT}" opacity="0.68" font-family="Inter, Arial, sans-serif" font-size="14">100 studies · 96 px and 48 px widths · light and dark surfaces</text>
{chr(10).join(cards)}
</svg>
'''


def render_shortlist_sheet(variants: list[Variant]) -> str:
    """Render the first visual-review shortlist with large and small proofs."""

    by_id = {variant.id: variant for variant in variants}
    selected = [by_id[variant_id] for variant_id in SHORTLIST_IDS]
    columns = 3
    card_width = 720
    card_height = 280
    gutter = 18
    margin = 40
    header_height = 118
    rows = (len(selected) + columns - 1) // columns
    width = margin * 2 + columns * card_width + (columns - 1) * gutter
    height = header_height + margin + rows * card_height + (rows - 1) * gutter + margin
    cards: list[str] = []

    for index, variant in enumerate(selected):
        column = index % columns
        row = index // columns
        card_x = margin + column * (card_width + gutter)
        card_y = header_height + margin + row * (card_height + gutter)
        dark = index % 2 == 1
        background = MIDNIGHT if dark else WHITE
        foreground = WHITE if dark else MIDNIGHT
        border = "#6E61FF" if variant.id in TOP_THREE_IDS else ("#1B2233" if dark else "#D8DEE9")
        border_width = 3 if variant.id in TOP_THREE_IDS else 1
        rank_label = "REFINE" if variant.id in TOP_THREE_IDS else "SHORTLIST"
        cards.append(
            f'''  <g id="shortlist-{variant.id}">
    <rect x="{card_x}" y="{card_y}" width="{card_width}" height="{card_height}" rx="16" fill="{background}" stroke="{border}" stroke-width="{border_width}"/>
    <text x="{card_x + 22}" y="{card_y + 28}" fill="{foreground}" font-family="Inter, Arial, sans-serif" font-size="15" font-weight="700">{variant.id}</text>
    <text x="{card_x + card_width - 22}" y="{card_y + 28}" fill="{foreground}" opacity="0.66" text-anchor="end" font-family="Inter, Arial, sans-serif" font-size="12">{rank_label} · {html.escape(variant.family_name)}</text>
    <g transform="translate({card_x + 86} {card_y + 46}) scale(0.55)" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
    <line x1="{card_x + 22}" y1="{card_y + 202}" x2="{card_x + card_width - 22}" y2="{card_y + 202}" stroke="{foreground}" opacity="0.14"/>
    <text x="{card_x + 22}" y="{card_y + 226}" fill="{foreground}" opacity="0.58" font-family="Inter, Arial, sans-serif" font-size="10">96 px</text>
    <g transform="translate({card_x + 72} {card_y + 211}) scale(0.096)" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
    <text x="{card_x + 400}" y="{card_y + 226}" fill="{foreground}" opacity="0.58" font-family="Inter, Arial, sans-serif" font-size="10">48 px</text>
    <g transform="translate({card_x + 450} {card_y + 211}) scale(0.048)" color="{foreground}" fill="currentColor">
      {render_shapes(variant)}
    </g>
  </g>'''
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="{SVG_NS}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="shortlist-title shortlist-desc">
  <title id="shortlist-title">Open Verse Wordmark — first shortlist</title>
  <desc id="shortlist-desc">Twelve studies retained after the first visual review. Indigo borders identify three directions recommended for refinement, not approved final logos.</desc>
  <rect width="{width}" height="{height}" fill="#EEF1F6"/>
  <text x="{margin}" y="56" fill="{MIDNIGHT}" font-family="Inter, Arial, sans-serif" font-size="30" font-weight="700">FIRST SHORTLIST · 12 / 100</text>
  <text x="{margin}" y="87" fill="{MIDNIGHT}" opacity="0.68" font-family="Inter, Arial, sans-serif" font-size="14">Indigo border = refine next · exploratory only · not an approved VERSE logo</text>
{chr(10).join(cards)}
</svg>
'''


def manifest_payload(variants: list[Variant]) -> dict[str, Any]:
    families: list[dict[str, Any]] = []
    seen: set[str] = set()
    for variant in variants:
        if variant.family_code not in seen:
            families.append(
                {
                    "code": variant.family_code,
                    "name": variant.family_name,
                    "nameJa": variant.family_name_ja,
                    "intent": variant.intent,
                    "range": f"{variant.id}–OVW-{variant.family_code}-10",
                }
            )
            seen.add(variant.family_code)
    return {
        "name": "Open Verse Wordmark Exploration",
        "status": "Exploratory — not an approved VERSE logo",
        "word": "VERSE",
        "count": len(variants),
        "familiesCount": len(families),
        "initialShortlist": list(SHORTLIST_IDS),
        "recommendedForRefinement": list(TOP_THREE_IDS),
        "viewBox": [0, 0, VIEWBOX_WIDTH, VIEWBOX_HEIGHT],
        "construction": "Custom SVG paths and primitives; no font dependency",
        "colorways": {
            "primary": {"name": "Midnight Black", "value": MIDNIGHT},
            "inverse": {"name": "White", "value": WHITE},
            "rule": "Use one color per mark. SVG defaults to Midnight Black and supports --verse-mark-color for inverse use.",
        },
        "evaluationCriteria": [
            "VERSE remains legible without explanatory context",
            "The final E suggests continuation without becoming an arrow",
            "The mark works in a single color on light and dark surfaces",
            "The geometry remains distinct at small sizes",
            "The system can extend to future VERSE sub-brand lockups",
            "The expression favors durable trust over trend-driven AI symbolism",
        ],
        "families": families,
        "variants": [
            {
                "id": variant.id,
                "file": f"variants/{variant.filename}",
                "family": variant.family_code,
                "familyName": variant.family_name,
                "intent": variant.intent,
                "description": description_for(variant),
                "shapeHash": shape_hash(variant),
                "parameters": variant.params,
            }
            for variant in variants
        ],
    }


def parameter_deltas(variant: Variant) -> str:
    deltas: list[str] = []
    for key, value in variant.params.items():
        if value != COMMON.get(key):
            if isinstance(value, list):
                shown = "/".join(number(float(item)) for item in value)
            elif isinstance(value, float):
                shown = number(value)
            elif value is True:
                shown = "on"
            else:
                shown = str(value)
            deltas.append(f"`{key}={shown}`")
    return " ".join(deltas) if deltas else "baseline"


def render_catalog(variants: list[Variant]) -> str:
    lines = [
        "# Open Verse Wordmark — Exploration Catalog",
        "",
        "> Status: Exploratory. None of these studies is an approved VERSE logo.",
        "",
        "100案を、ID・ファミリー・主要差分・検証仮説で比較するための生成カタログです。",
        "",
        "| ID | Family | 主要差分パラメータ | 仮説 |",
        "| --- | --- | --- | --- |",
    ]
    for variant in variants:
        intent = variant.intent.replace("|", "\\|")
        lines.append(
            f"| `{variant.id}` | {variant.family_code} {variant.family_name} | "
            f"{parameter_deltas(variant)} | {intent} |"
        )
    lines.extend(
        [
            "",
            "Generated by `generate.py`. Geometry is compared by `shapeHash` in `manifest.json`.",
            "",
        ]
    )
    return "\n".join(lines)


def parse_svg(path: Path) -> None:
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        raise ValueError(f"invalid SVG XML: {path}: {exc}") from exc
    if root.tag != f"{{{SVG_NS}}}svg":
        raise ValueError(f"unexpected SVG root in {path}")
    if not root.attrib.get("viewBox"):
        raise ValueError(f"missing viewBox in {path}")


def validate_outputs(variants: list[Variant]) -> None:
    hashes = [shape_hash(variant) for variant in variants]
    if len(set(hashes)) != 100:
        duplicates = sorted({value for value in hashes if hashes.count(value) > 1})
        raise ValueError(f"wordmark geometry is not unique: {duplicates[:3]}")
    expected_files = [VARIANTS_DIR / variant.filename for variant in variants]
    missing = [str(path) for path in expected_files if not path.is_file()]
    if missing:
        raise ValueError(f"missing generated variants: {', '.join(missing[:5])}")
    for path in expected_files:
        parse_svg(path)
        source = path.read_text(encoding="utf-8")
        if "<title" not in source or "<desc" not in source or "<metadata" not in source:
            raise ValueError(f"missing accessible metadata in {path}")
        if "<text" in source:
            raise ValueError(f"font-rendered logo text found in {path}")
        if "#6E61FF" in source or "#2DD4F0" in source:
            raise ValueError(f"non-monochrome brand accent found in {path}")
    parse_svg(CONTACT_SHEET)
    parse_svg(SMALL_SIZE_SHEET)
    parse_svg(SHORTLIST_SHEET)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("count") != 100 or len(manifest.get("variants", [])) != 100:
        raise ValueError("manifest does not contain exactly 100 variants")
    if len({item["id"] for item in manifest["variants"]}) != 100:
        raise ValueError("manifest variant IDs are not unique")
    if manifest.get("initialShortlist") != list(SHORTLIST_IDS):
        raise ValueError("manifest shortlist does not match the reviewed set")
    if manifest.get("recommendedForRefinement") != list(TOP_THREE_IDS):
        raise ValueError("manifest refinement set does not match the reviewed set")
    if {item["shapeHash"] for item in manifest["variants"]} != set(hashes):
        raise ValueError("manifest shape hashes do not match generated geometry")
    catalog = CATALOG.read_text(encoding="utf-8")
    if sum(1 for variant in variants if f"`{variant.id}`" in catalog) != 100:
        raise ValueError("catalog does not index exactly 100 variant IDs")


def generate(variants: list[Variant]) -> None:
    VARIANTS_DIR.mkdir(parents=True, exist_ok=True)
    for variant in variants:
        (VARIANTS_DIR / variant.filename).write_text(
            render_variant_svg(variant), encoding="utf-8"
        )
    CONTACT_SHEET.write_text(render_contact_sheet(variants), encoding="utf-8")
    SMALL_SIZE_SHEET.write_text(render_small_size_sheet(variants), encoding="utf-8")
    SHORTLIST_SHEET.write_text(render_shortlist_sheet(variants), encoding="utf-8")
    CATALOG.write_text(render_catalog(variants), encoding="utf-8")
    MANIFEST.write_text(
        json.dumps(manifest_payload(variants), ensure_ascii=False, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate existing generated files without rewriting them",
    )
    args = parser.parse_args()
    variants = build_variants()
    if not args.check:
        generate(variants)
    validate_outputs(variants)
    action = "Validated" if args.check else "Generated and validated"
    print(f"{action} {len(variants)} Open Verse wordmark variants in {ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
