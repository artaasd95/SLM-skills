# SLM-skills banner generator

Local, offline generator for the README banner. It writes SVG files and renders matching PNG files with WeasyPrint and `pdftocairo`, using the fonts bundled in `fonts/`. It makes no network calls and writes no log files.

## Files

| Path | Contents |
| --- | --- |
| `generate_banner.py` | Builds the dark and light 1600x400 banners |
| `fonts/` | Plus Jakarta Sans and IBM Plex Sans, used for rendering |
| `requirements.txt` | Python packages needed to render PNG files |
| `../github_banners/` | Generated `readme_banner_1600x400_dark` and `readme_banner_1600x400_light` SVG and PNG files |

## Design

The banner follows the personal brand of Arta Asadi: graphite and obsidian surfaces, champagne-gold accents, a fine drafting grid, quiet hexagonal facets, and the hexagonal AA monogram. The text is the project name only. The right side shows a small stack of unlabeled skill documents.

## Rebuild

From `assets/generator/`:

```bash
pip install -r requirements.txt   # plus poppler-utils for pdftocairo
python3 generate_banner.py
```

Optional arguments:

```bash
python3 generate_banner.py --name "SLM-skills" --line ""
```

`--line` adds a short line under the name. Leave it empty for the name-only banner.

## README header

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/github_banners/readme_banner_1600x400_dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/github_banners/readme_banner_1600x400_light.svg">
    <img alt="SLM-skills" src="./assets/github_banners/readme_banner_1600x400_light.png" width="100%">
  </picture>
</p>
```
