#!/usr/bin/env python3
"""Generate an offline design blueprint and token bundle."""

import argparse
from html import escape
import json
from pathlib import Path
import re

THEMES = {
    theme["id"]: theme
    for theme in json.loads((Path(__file__).resolve().parents[1] / "themes.json").read_text(encoding="utf-8"))
}
FONTS = {
    "editorial": "Georgia, 'Times New Roman', serif",
    "system": "system-ui, sans-serif",
    "mono": "ui-monospace, Menlo, monospace",
}
COLORS = ("paper", "surface", "ink", "muted", "accent", "rule", "on-accent")


def luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in channels]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first, second):
    dark, light = sorted((luminance(first), luminance(second)))
    return (light + 0.05) / (dark + 0.05)


def create_bundle(theme, product, accent=None):
    theme = dict(theme)
    if accent and re.fullmatch(r"#[a-fA-F0-9]{6}", accent):
        theme["accent"] = accent.upper()
    theme["on-accent"] = max(("#FFFFFF", "#1B1F1D", "#000000"), key=lambda ink: contrast(ink, theme["accent"]))
    product = " ".join(product.split()) or "Fieldwork"
    color_tokens = {name: theme[name] for name in COLORS}
    font = FONTS[theme["type"]]
    radius = theme["radius"]
    pairs = [("Body / canvas", "ink", "paper"), ("Muted / canvas", "muted", "paper"),
             ("Body / surface", "ink", "surface"), ("Accent / canvas", "accent", "paper"),
             ("Action text / accent", "on-accent", "accent")]
    audit = [
        {"pair": label, "ratio": round(value, 2), "aa": value >= 4.5, "aaa": value >= 7}
        for label, foreground, background in pairs
        for value in [contrast(theme[foreground], theme[background])]
    ]
    data = {
        "product": product, "theme": theme["name"], "color": color_tokens,
        "typography": {"display": font, "body": "system-ui, sans-serif", "numeric": "tabular-nums"},
        "spacing": {"unit": "4px", "section": "48px"}, "radius": f"{radius}px",
        "contrast": audit,
    }
    color_lines = "".join(f"  --color-{key}: {value};\n" for key, value in color_tokens.items())
    css = (f":root {{\n{color_lines}  --font-display: {font};\n"
           f"  --font-body: system-ui, sans-serif;\n  --radius: {radius}px;\n"
           "  --space-unit: 4px;\n  --space-section: 48px;\n}\n"
           ".metric, .numeric { font-variant-numeric: tabular-nums; }\n")
    palette = "\n".join(f"- {key}: {value}" for key, value in color_tokens.items())
    rows = "\n".join(
        f"| {row['pair']} | {row['ratio']:.2f}:1 | {'Pass' if row['aa'] else 'Fail'} | "
        f"{'Pass' if row['aaa'] else 'Fail'} |" for row in audit
    )
    markdown_name = re.sub(r"([\\#*_<>|])", r"\\\1", product)
    markdown = f"""# {markdown_name} design blueprint

## Direction

{theme['name']}

{theme['direction']}

## Color

{palette}

## Typography and spacing

- Display: {font}
- Body: system-ui, sans-serif
- Numbers: tabular-nums for metrics and monetary values
- Space on a 4px grid, with 48px between major sections
- Corner radius: {radius}px

## Components and states

- Hero: Lead with a concrete benefit and one primary action.
- Metric row: Label the unit and period. Align values and show a baseline.
- Table: Use semantic headers, hairline dividers and right-aligned figures.
- Form: Keep visible labels and reserve room for validation messages.
- Alert: Name the state, explain the consequence and give the next action.
- Motion: Reserve transform for press feedback. Respect reduced-motion preferences.

## WCAG 2.1 contrast for normal text

| Color pair | Ratio | AA (4.5:1) | AAA (7:1) |
| --- | ---: | --- | --- |
{rows}
"""
    preview = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(product)} preview</title><style>{css}
*{{box-sizing:border-box}}body{{margin:0;background:var(--color-paper);color:var(--color-ink);font:16px/1.55 var(--font-body)}}
main{{margin:8vh auto;padding:28px;width:min(680px,92%);background:var(--color-surface);border:1px solid var(--color-rule);border-radius:var(--radius)}}
h1{{font:clamp(2.5rem,8vw,4rem)/1 var(--font-display);overflow-wrap:anywhere}}small{{color:var(--color-muted)}}
a{{display:inline-block;padding:.6em 1em;background:var(--color-accent);color:var(--color-on-accent);border-radius:var(--radius)}}
</style><main><small>{escape(theme['name'])}</small><h1>{escape(product)}</h1>
<p>{escape(theme['direction'])}</p><a href="#metrics">View metrics</a>
<h2 id="metrics">Weekly report</h2><p class="metric">24 active projects · 98.4% on time</p></main></html>
"""
    return {"DESIGN.md": markdown, "tokens.css": css,
            "design-tokens.json": json.dumps(data, indent=2, ensure_ascii=False) + "\n", "preview.html": preview}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme", choices=THEMES, default="warm-editorial-paper")
    parser.add_argument("--product", default="Fieldwork", help="Product name for the blueprint")
    parser.add_argument("--accent", help="Optional six-digit hex color, including #")
    parser.add_argument("--out", type=Path, default=Path("design-output"), help="Output directory")
    args = parser.parse_args()
    theme = THEMES[args.theme]
    bundle = create_bundle(theme, args.product, args.accent)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, content in bundle.items():
        (args.out / name).write_text(content, encoding="utf-8")
    if args.accent and not re.fullmatch(r"#[a-fA-F0-9]{6}", args.accent):
        print(f"Invalid accent. Using {theme['accent']}.")
    print(f"Generated {len(bundle)} files for {theme['name']}. See DESIGN.md for WCAG 2.1 results.")


if __name__ == "__main__":
    main()
