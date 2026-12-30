#!/usr/bin/env python3
"""
SLM-skills banner generator.

100% local and offline. Writes deterministic SVG banners and renders matching
PNG files with WeasyPrint and pdftocairo (poppler-utils), using the bundled
fonts in ./fonts. No network access and no log files.

Usage (from this folder):
    pip install -r requirements.txt      # plus poppler-utils for pdftocairo
    python3 generate_banner.py
    python3 generate_banner.py --name "SLM-skills" --line ""

Outputs into ../github_banners/:
    readme_banner_1600x400_dark.svg / .png
    readme_banner_1600x400_light.svg / .png
"""

from __future__ import annotations

import argparse
import logging
import math
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

logging.disable(logging.CRITICAL)

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"
OUT = HERE.parent / "github_banners"

W, H = 1600, 400

# Personal brand palette: graphite / obsidian with champagne gold.
THEMES = {
    "dark": dict(
        bg1="#17181B", bg2="#1C1D20", bg3="#232427",
        grid="#DCE1E2", grid_op=0.045,
        hex="#DCE1E2", hex_op=0.05,
        border="#34363B",
        ink="#F8F7F4", ink2="#C9CBD0",
        gold="#CEA660", gold_hi="#E9C378", gold_deep="#90692E",
        silver="#DCE1E2",
        badge_fill="#202124", badge_border="#3A3C42",
        mono_a="#F8F7F4", mono_b="#CEA660", mono_hex="#CEA660",
        card="#212226", card_border="#3A3C42", card_line="#4A4D55",
        shadow=0.35,
    ),
    "light": dict(
        bg1="#F8F7F3", bg2="#F6F5F1", bg3="#EEECE5",
        grid="#1C1D20", grid_op=0.04,
        hex="#1C1D20", hex_op=0.045,
        border="#D8D5CC",
        ink="#1C1D20", ink2="#4A4D53",
        gold="#90692E", gold_hi="#AE8846", gold_deep="#90692E",
        silver="#8C9096",
        badge_fill="#FFFFFF", badge_border="#D8D5CC",
        mono_a="#1C1D20", mono_b="#90692E", mono_hex="#90692E",
        card="#FFFFFF", card_border="#D8D5CC", card_line="#C9C5BA",
        shadow=0.08,
    ),
}


def esc(t: str) -> str:
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def hexagon(cx: float, cy: float, r: float) -> str:
    pts = []
    for i in range(6):
        a = math.radians(60 * i - 30)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def hex_field(t: dict) -> str:
    """Quiet hexagonal facets, fading in toward the right edge."""
    r = 46.0
    dx = math.sqrt(3) * r
    dy = 1.5 * r
    out = []
    row = 0
    y = -r
    while y < H + r:
        x = -dx + (dx / 2 if row % 2 else 0)
        while x < W + dx:
            if x > 820:
                fade = min(1.0, (x - 820) / 500)
                op = t["hex_op"] * fade
                if op > 0.004:
                    out.append(
                        f'<polygon points="{hexagon(x, y, r)}" fill="none" '
                        f'stroke="{t["hex"]}" stroke-opacity="{op:.3f}" stroke-width="1.2"/>'
                    )
            x += dx
        y += dy
        row += 1
    return "\n  ".join(out)


def monogram(t: dict, x: float, y: float, size: float) -> str:
    """AA monogram from artaasd95/assets, scaled from its 120x120 viewBox."""
    s = size / 120.0
    return f'''<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">
    <polygon points="60,8 106,34 106,86 60,112 14,86 14,34" stroke="{t["mono_hex"]}" stroke-width="2" fill="none"/>
    <polygon points="60,15 100,38 100,82 60,105 20,82 20,38" stroke="{t["mono_hex"]}" stroke-width="0.9" stroke-opacity="0.45" fill="none"/>
    <path d="M31 82 L49 36 L67 82" stroke="{t["mono_a"]}" stroke-width="4.5" stroke-linecap="square" stroke-linejoin="miter" fill="none"/>
    <line x1="38.5" y1="67" x2="59.5" y2="67" stroke="{t["mono_a"]}" stroke-width="3.2"/>
    <path d="M53 82 L71 36 L89 82" stroke="{t["mono_b"]}" stroke-width="4.5" stroke-linecap="square" stroke-linejoin="miter" fill="none"/>
    <line x1="60.5" y1="67" x2="81.5" y2="67" stroke="{t["mono_b"]}" stroke-width="3.2"/>
  </g>'''


def skill_cards(t: dict, uid: str) -> str:
    """Right-side motif: a small stack of skill documents, general and unlabeled."""
    x, y, w, h = 1064, 62, 452, 280
    corners = []
    L = 18
    for (cx, cy, sx, sy) in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)):
        corners.append(
            f'<path d="M{cx} {cy + sy * L} L{cx} {cy} L{cx + sx * L} {cy}" fill="none" '
            f'stroke="{t["gold"]}" stroke-opacity="0.75" stroke-width="2"/>'
        )

    def card(cx, cy, cw, ch, lines, accent, tilt=0.0):
        body = [
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{t["card"]}" '
            f'stroke="{t["card_border"]}" stroke-width="1.5" filter="url(#{uid}_shadow)"/>',
            f'<rect x="{cx + 22}" y="{cy + 22}" width="34" height="5" rx="2.5" fill="{accent}"/>',
        ]
        ly = cy + 48
        for i, frac in enumerate(lines):
            col = t["card_line"]
            body.append(
                f'<rect x="{cx + 22}" y="{ly}" width="{(cw - 44) * frac:.1f}" height="6" rx="3" '
                f'fill="{col}" fill-opacity="{0.95 - 0.12 * i:.2f}"/>'
            )
            ly += 20
        g = "\n    ".join(body)
        if tilt:
            mx, my = cx + cw / 2, cy + ch / 2
            return f'<g transform="rotate({tilt} {mx:.1f} {my:.1f})">\n    {g}\n  </g>'
        return f"<g>\n    {g}\n  </g>"

    cards = [
        card(1130, 104, 250, 150, [0.82, 0.64, 0.74, 0.48], t["silver"], tilt=-7),
        card(1186, 122, 250, 150, [0.78, 0.58, 0.70, 0.42], t["gold_hi"], tilt=-3),
        card(1240, 142, 250, 156, [0.84, 0.62, 0.74, 0.52], t["gold"], tilt=0),
    ]
    return "\n  ".join(corners + cards)


def banner_svg(theme: str, name: str, line: str) -> str:
    t = THEMES[theme]
    uid = f"slm_{theme}"
    grid = []
    for gx in range(80, W, 80):
        grid.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}" stroke-width="1"/>')
    for gy in range(80, H, 80):
        grid.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}" stroke-width="1"/>')

    badge_x, badge_y, badge = 78, 112, 176
    mono_size = 124
    text_x = 296
    if line:
        text = f'''<text x="{text_x}" y="206" font-family="'Plus Jakarta Sans', sans-serif" font-weight="800" font-size="84" letter-spacing="-2.2" fill="{t["ink"]}">{esc(name)}</text>
  <rect x="{text_x}" y="228" width="64" height="4" rx="2" fill="{t["gold"]}"/>
  <text x="{text_x}" y="272" font-family="'IBM Plex Sans', sans-serif" font-weight="500" font-size="28" letter-spacing="0.2" fill="{t["ink2"]}">{esc(line)}</text>'''
    else:
        text = f'''<rect x="{text_x}" y="142" width="64" height="4.5" rx="2.25" fill="{t["gold"]}"/>
  <text x="{text_x}" y="236" font-family="'Plus Jakarta Sans', sans-serif" font-weight="800" font-size="88" letter-spacing="-2.2" fill="{t["ink"]}">{esc(name)}</text>'''

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(name)}">
  <title>{esc(name)}</title>
  <defs>
    <linearGradient id="{uid}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg1"]}"/>
      <stop offset="55%" stop-color="{t["bg2"]}"/>
      <stop offset="100%" stop-color="{t["bg3"]}"/>
    </linearGradient>
    <radialGradient id="{uid}_spot" cx="80%" cy="50%" r="46%">
      <stop offset="0%" stop-color="{t["gold"]}" stop-opacity="{0.10 if theme == "dark" else 0.08}"/>
      <stop offset="100%" stop-color="{t["gold"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{uid}_rule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["gold_deep"]}"/>
      <stop offset="45%" stop-color="{t["gold"]}"/>
      <stop offset="100%" stop-color="{t["gold_hi"]}"/>
    </linearGradient>
    <linearGradient id="{uid}_badge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["badge_fill"]}"/>
      <stop offset="100%" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <filter id="{uid}_shadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="{t["shadow"]}"/>
    </filter>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#{uid}_bg)"/>
  <rect width="{W}" height="{H}" fill="url(#{uid}_spot)"/>
  {"".join(grid)}
  {hex_field(t)}
  <rect x="0" y="0" width="{W}" height="6" fill="url(#{uid}_rule)"/>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="none" stroke="{t["border"]}" stroke-width="2"/>
  <rect x="{badge_x}" y="{badge_y}" width="{badge}" height="{badge}" rx="36" fill="url(#{uid}_badge)" stroke="{t["badge_border"]}" stroke-width="1.5"/>
  {monogram(t, badge_x + (badge - mono_size) / 2, badge_y + (badge - mono_size) / 2, mono_size)}
  {text}
  {skill_cards(t, uid)}
</svg>
'''


def font_css() -> str:
    pjs = (FONTS / "PlusJakartaSans-VariableFont_wght.ttf").resolve().as_uri()
    ibm = (FONTS / "IBMPlexSans-VariableFont_wdth,wght.ttf").resolve().as_uri()
    return f"""
    @font-face {{ font-family: 'Plus Jakarta Sans'; src: url('{pjs}') format('truetype'); font-weight: 200 800; }}
    @font-face {{ font-family: 'IBM Plex Sans'; src: url('{ibm}') format('truetype'); font-weight: 100 700; }}
    """


def render_png(svg: str, png: Path, scale: int = 1) -> None:
    import weasyprint

    html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        + font_css()
        + f"@page {{ size: {W}px {H}px; margin: 0; }}"
        + f"html, body {{ margin: 0; padding: 0; width: {W}px; height: {H}px; overflow: hidden; }}"
        + f"svg {{ display: block; width: {W}px; height: {H}px; }}"
        + "</style></head><body>" + svg + "</body></html>"
    )
    png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "banner.pdf"
        weasyprint.HTML(string=html).write_pdf(str(pdf))
        subprocess.run(
            ["pdftocairo", "-png", "-r", str(96 * scale), "-singlefile", str(pdf), str(Path(tmp) / "banner")],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        im = Image.open(Path(tmp) / "banner.png").convert("RGB")
        if im.size != (W * scale, H * scale):
            im = im.resize((W * scale, H * scale), Image.Resampling.LANCZOS)
        im.save(png, format="PNG", optimize=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate the SLM-skills README banners locally.")
    ap.add_argument("--name", default="SLM-skills")
    ap.add_argument("--line", default="", help="Optional short general line under the name. Empty means name only.")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()
    out = Path(args.out)
    for theme in ("dark", "light"):
        svg = banner_svg(theme, args.name, args.line)
        stem = out / f"readme_banner_1600x400_{theme}"
        stem.with_suffix(".svg").write_text(svg, encoding="utf-8")
        render_png(svg, stem.with_suffix(".png"))
        print(f"wrote {stem.with_suffix('.svg').name} and {stem.with_suffix('.png').name}")


if __name__ == "__main__":
    main()
