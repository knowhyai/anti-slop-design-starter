# Anti-Slop Design Starter

> **Live browser demo & full guide (zero upload):** [https://skill.knowhy.net/skills/anti-slop-design-kit/](https://skill.knowhy.net/skills/anti-slop-design-kit/) · [All 12 Offline Skills](https://skill.knowhy.net/)

An offline, zero-dependency design system workbench and AI-slop auditor from **Knowhy Studio**. Built for developers and indie teams using Claude Code, Cursor, Codex, or plain HTML/CSS who want crisp editorial interfaces instead of generic purple-gradient AI templates.

- **Try instantly in your browser (no download):** [Run Free Demo on itch.io](https://knowhy.itch.io/anti-slop-design-kit)
- **Anti-Slop Design System Kit v1.1 ($6 one-time · 6-language offline UI):** [Gumroad](https://orientai.gumroad.com/l/anti-slop-design-kit) · [Ko-fi](https://ko-fi.com/s/7db5f18f7a) · [itch.io](https://knowhy.itch.io/anti-slop-design-kit)
- **Knowhy Studio Complete Offline Bundle v1.2 (10-in-1 · $19, Save 61%):** [Gumroad](https://orientai.gumroad.com/l/knowhy-complete-bundle) · [Ko-fi](https://ko-fi.com/s/416e113a4d) · [itch.io](https://itch.io/s/230808/knowhy-studio-complete-offline-bundle-8-in-1)

![Anti-Slop Before and After Comparison](assets/before-after.png)

![Blueprint Studio with Live WCAG Contrast Audit](assets/blueprint-studio.png)

## Quick Start (Zero Dependencies)

### 1. Open the Offline Browser Studio

Open [`demo/index.html`](demo/index.html) directly in any modern browser (100% offline, zero external CDN requests):

- Explore **4 starter design directions** with live WCAG 2.1 contrast auditing
- Paste HTML/CSS or copy into the **Slop Auditor** to score common AI-template smells and inspect clean patches
- Test **4 micro-interaction motion presets** with `prefers-reduced-motion` CSS output

### 2. Generate a `DESIGN.md` Blueprint via CLI

Requires only Python 3.9+ standard library:

```sh
python3 skills/design-md-gen/scripts/run.py --theme warm-editorial-paper --product "Fieldwork" --out design-output
```

Open `design-output/preview.html` and inspect `design-output/DESIGN.md`, `tokens.css`, and `design-tokens.json`. Run with `--help` to list all starter themes.

## Free Starter vs. Anti-Slop Design System Kit v1.1 ($6)

| Included | Free Starter (MIT) | Full Kit v1.1 ($6) |
| --- | :---: | :---: |
| Offline HTML Workbench | 4 starter directions | **All 12 original directions** |
| Offline 6-Language UI (EN / 日本語 / 简体中文 / 繁體中文 / Español / Deutsch) | English | **Built-in 6-language offline switching** |
| Live WCAG 2.1 Contrast & `DESIGN.md` Export | Yes | Yes + `tokens.css` & JSON |
| AI-Slop UI & Copy Auditor | Yes | Yes + full CLI (`web-slop-audit`) |
| Micro-Interaction Motion Lab | Yes | Yes + CSS auditor CLI (`motion-polish`) |
| Editorial B2B Dashboard Lab (CSV → HTML) | — | **Yes + CLI (`dashboard-deslop`)** |
| 4-in-1 AI Agent Skills (`SKILL.md` for Claude Code / Cursor / Codex) | 1 starter skill | **All 4 skills** |
| Standalone Production HTML Templates | — | **3 templates (Landing, SaaS Dashboard, Docs)** |

- **Buy Anti-Slop Design System Kit v1.1 ($6 one-time):** [Gumroad](https://orientai.gumroad.com/l/anti-slop-design-kit) · [Ko-fi](https://ko-fi.com/s/7db5f18f7a) · [itch.io](https://knowhy.itch.io/anti-slop-design-kit)
- **Get 10 offline studios — Knowhy Studio Complete Offline Bundle v1.2 (10-in-1 · $19, Save 61%):** [Gumroad](https://orientai.gumroad.com/l/knowhy-complete-bundle) · [Ko-fi](https://ko-fi.com/s/416e113a4d) · [itch.io](https://itch.io/s/230808/knowhy-studio-complete-offline-bundle-8-in-1) · [Try all 8 Free Browser Demos](https://knowhy.itch.io/)

## License

This starter repository is released under the MIT License. See [LICENSE](LICENSE).
