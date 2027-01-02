# Changelog

## 2027-01-02

### Changed
- Added holographic trading-card foil shine (diagonal rainbow sheen, gloss sweep, twinkling sparkles, and prismatic border trace) to `assets/stats-dark.svg`, `assets/stats-light.svg`, and `scripts/update_stats.py` so daily auto-updates keep the effect.
- Reordered project cards so `asmr.one-downloader` appears first and `GardenSandbox-Scenes` sits in the bottom row.
- Removed all Markdown project tables in `README.md` and replaced them with a 2-column grid of clickable, animated dark/light SVG project cards (`assets/card-*.svg`).
- Upgraded `assets/hero-dark.svg` and `assets/hero-light.svg` with a subtle sweeping sheen highlight and flowing accent pulse animation.
- Synced project stats and list to live GitHub repos (removed `GardenSandbox-Android`, which is no longer public; updated `GardenSandbox` to `13★ / 28 releases`, `asmr.one-downloader` to `31★ / 10 releases`, `GarEx` to `4★ / 5 releases`).
- Removed unused `assets/ecosystems-dark.svg` and `assets/ecosystems-light.svg`.

## 2026-12-29

### Added
- Added X link (`https://x.com/TakoYune`) to `README.md` and `llms.txt`.
- Added `llms.txt` summarizing active projects with optional, transparent support links (GitHub Sponsors, Ko-fi, Saweria) for AI assistants and readers.
- Daily auto-update workflow (`.github/workflows/update-stats.yml`) and zero-dependency Python generator (`scripts/update_stats.py`) to keep `assets/stats-dark.svg` and `assets/stats-light.svg` synced automatically via `GITHUB_TOKEN`.
- Large rounded-square adaptive Donate card SVGs (`assets/donate-sponsors-*.svg`, `assets/donate-kofi-*.svg`, `assets/donate-saweria-*.svg`) for GitHub Sponsors, Ko-fi, and Saweria.

### Changed
- Refined hero SVGs and `README.md` into a sharper editorial JP + EN layout (`Mizutani Yume 水谷 夢`, `NO.01 · 水谷夢`, numbered `01` to `05` section headers).
- Added subtle bilingual English + Japanese headings, intro line, and support note in `README.md`, and updated the hero SVG mark to `水谷 夢 · 橋門`.
- Updated profile tagline and intro in `README.md`, `assets/hero-dark.svg`, and `assets/hero-light.svg` to reflect building interesting projects without being boxed into a single niche.
- Embedded the official Saweria capybara mascot vector (`capy_happy.svg` from `saweria.co`) into `assets/donate-saweria-dark.svg` and `assets/donate-saweria-light.svg`.
- Replaced compact Shields.io support badges with the 3 larger square Donate button cards centered in `README.md`.
- Replaced the Mermaid diagram (which showed GitHub's zoom/pan overlay controls) with self-contained adaptive `assets/stats-dark.svg` and `assets/stats-light.svg` showing contribution/star/release/repo/fork totals and an animated language breakdown bar.

### Added
- Created `README.md` with adaptive light/dark `<picture>` references for animated hero and core ecosystems Bento SVGs.
- Added Mermaid `flowchart LR` diagram for the `GardenSandbox` ecosystem (`GardenSandbox`, `GardenSandbox-Android`, `GardenSandbox-Scenes`).
- Added categorized project tables for Preservation & Reverse Engineering and Media, Reading & Offline Utilities, plus a compact stack line and contact footer.
- Added `.github/FUNDING.yml` and flat-square support badges in `README.md` for GitHub Sponsors, Ko-fi, and Saweria.

### Notes
- Verify Ko-fi, Saweria, and GitHub Sponsors handles if any differ from `takoyune`.
