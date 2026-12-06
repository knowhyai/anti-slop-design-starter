---
name: design-md-gen
description: Generate a design blueprint, color tokens and a contrast report for an interface.
---

# Design blueprint generator

Run `python3 skills/design-md-gen/scripts/run.py --theme warm-editorial-paper --product "Fieldwork" --out design-output`.

Choose a direction from `--help`. Pass an optional six-digit hex with `--accent '#1E4D3B'`. Invalid accents fall back to the direction's default. Open `preview.html`, check the normal-text WCAG 2.1 results in `DESIGN.md`, and inspect CSS and JSON tokens before integrating them. For accent labels that fail, use the generated action-text pairing or choose a darker/lighter accent.
