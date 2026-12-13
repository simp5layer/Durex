# Durex — Report Drafter (`v2.0` for Antigravity)

Unified Antigravity plugin for drafting and compiling publication-grade academic, technical, and laboratory reports in LaTeX (King Abdulaziz University / Department of Nuclear Engineering house format).

Replaces the v1 two-agent split (`lab-report-drafter` + `code-guru`) with a single end-to-end pipeline integrated with [`blader/humanizer`](https://github.com/blader/humanizer).

## Installation in Antigravity (`agy`)

1. Install the companion **Humanizer** plugin:
   ```bash
   git clone https://github.com/blader/humanizer /tmp/humanizer
   # Package or install humanizer into ~/.gemini/config/plugins/humanizer
   ```
2. Install **Durex (`report-drafter`)**:
   ```bash
   git clone https://github.com/simp5layer/Durex /tmp/Durex
   agy plugin validate --strict /tmp/Durex
   agy plugin install /tmp/Durex
   ```

## Workflow (`skills/report-drafter/SKILL.md`)

1. **Ingest Rubric & Course Assets** — Reads `.docx` rubrics, `.pdf` lab manuals/lectures, and project images.
2. **Prepare Logos & Figures** — Alpha-crops university (`KAU_cropped.png`) and department (`NucyLogo_cropped.png`) logos via `scripts/init_report.py` so both align at `1.55 cm` on the cover page, extracts/renders sharp figures into `figures/`, and logs provenance in `FIGURE-SOURCES.md`.
3. **Concise Factual Draft (`draft.md`)** — Compact, rubric-aligned sections (1–2 paragraph max introduction, short captions, no abbreviations in headings or captions, every float referenced inline).
4. **Mandatory Humanizer Pass (`draft-final.md`)** — Runs every word of prose, captions, headings, and table notes through the `humanizer` skill while preserving all numbers, units, equations, direct quotes, and citation keys verbatim.
5. **KAU LaTeX Typesetting (`<slug>.tex`)** — Uses `references/kau-report-template.tex` (cover page, Roman front matter with Abstract/ToC/LoF/LoT, Arabic body, superscript hyperlinked IEEE citations ordered by first appearance, `booktabs` tables, `\figorplaceholder`, and `references/hwlst.sty` for code listings).
6. **Compile & Visual QA** — Builds via `latexmk -pdf` and audits `.log` + rendered page PNGs via `scripts/inspect_pdf.py`.

## Repository Layout

```text
├── plugin.json
├── assets/
│   └── logo.svg
├── rules/
│   └── AGENTS.md
├── skills/
│   └── report-drafter/
│       ├── SKILL.md
│       ├── assets/
│       │   ├── KAU_cropped.png
│       │   └── NucyLogo_cropped.png
│       ├── references/
│       │   ├── hwlst.sty
│       │   ├── kau-report-template.tex
│       │   └── writing-and-latex-checklist.md
│       └── scripts/
│           ├── init_report.py
│           └── inspect_pdf.py
└── legacy/
    ├── homework-template/   # Original LaTeX homework template (main.tex, hwlst.sty, citations.bib)
    └── v1-agents/           # Legacy split agents (lab-report-drafter.md, code-guru.md)
```
