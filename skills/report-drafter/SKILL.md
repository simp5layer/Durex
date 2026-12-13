---
name: report-drafter
description: >-
  End-to-end academic, technical, and laboratory report drafting and LaTeX PDF compilation
  workflow (modern unified successor to Durex's lab-report-drafter and code-guru). Use
  whenever the user asks to create, draft, write, format, update, or compile any report,
  lab write-up, course report, or LaTeX report PDF. Automatically applies Omar Fatani's
  King Abdulaziz University / Nuclear Engineering branding and logos, enforces concise
  rubric-aligned structure, runs a mandatory Humanizer pass via the installed humanizer
  plugin on every word of prose, and compiles + visually inspects the final hyperlinked PDF.
---

# Report Drafter (Unified Durex + Humanizer Pipeline)

This skill unifies the legacy two-agent `Durex` workflow (`lab-report-drafter` + `code-guru`) into a single disciplined pipeline that takes raw course inputs (rubrics, lab manuals, lecture PDFs, instrument photos, data, or topic prompts) and produces a publication-grade, humanized, compiled King Abdulaziz University PDF report.

## Prerequisites — Read Before Drafting

1. **Activate the `humanizer` plugin (NON-NEGOTIABLE):**
   - Always read `/Users/fsociety/.gemini/config/plugins/humanizer/skills/humanizer/SKILL.md` before writing report prose.
   - Every word of report text — abstract, body paragraphs, bullet points, figure captions, table titles, and table footnotes — **must** undergo a dedicated `humanizer` editorial pass (`draft.md` $\to$ `draft-final.md`) before entering LaTeX.
2. **Read the House Checklist:**
   - Read [references/writing-and-latex-checklist.md](./references/writing-and-latex-checklist.md) for student metadata defaults (`Omar Fatani`, ID `2338450`, King Abdulaziz University, Department of Nuclear Engineering), caption/heading rules, and LaTeX bibliography traps.

---

## Six-Phase Execution Workflow

### Phase 1: Context, Rubric & Asset Discovery

1. **Inspect the Workspace & Parent Course Folder:**
   - Check the current directory and parent course directory for grading rubrics (`.docx`, `.pdf`, `.md`), lab manuals, lecture slides, existing notes, or sample reports.
   - Read `.docx` files cleanly using `pandoc "<file>.docx" -t markdown` or `textutil -convert txt -stdout "<file>.docx"`.
   - Read `.pdf` files directly with `read_file` (or extract text/metadata via `pdftotext` / `pdfinfo`).
2. **Survey Visual Assets:**
   - Inspect all available photos, plots, and schematics in the project directory using `read_file` so figure descriptions accurately match what each image shows.
   - Identify course metadata: **Course Title & Code** (e.g., `NE-321`), **Instructor Name**, **Report Title**, required sections, and any target length/rubric weightings.
   - **Clarify Ambiguities Early:** If essential data (such as experimental measurements, instructor name when absent from all course files, or ambiguous rubric choices) cannot be determined from the workspace or parent course files, ask the user concisely before guessing.

### Phase 2: Literature Verification & Figure Preparation

1. **Scaffold Logos & Workspace:**
   - Run [scripts/init_report.py](./scripts/init_report.py) to alpha-crop the university logo (`KAU_cropped.png`) and department logo (`NucyLogo_cropped.png`) from `/Users/fsociety/Desktop/Uni/UniLogos/` and create `figures/`:
     ```bash
     python3 ~/.gemini/config/plugins/report-drafter/skills/report-drafter/scripts/init_report.py \
       --dir "<report_dir>" --logos-only
     ```
2. **Prepare Figures & `FIGURE-SOURCES.md`:**
   - Place clean figures into `<report_dir>/figures/`.
   - For vector or embedded diagrams in course PDFs or open-access references, render/crop at high DPI (300–400 DPI) and verify sharpness via `read_file`.
   - For reaction chains, simple schematics, or geometric layouts that would look blurry as low-res bitmaps, draw them directly in vector **TikZ** inside LaTeX or generate crisp high-DPI plots via Python (`matplotlib`).
   - If a user-supplied lab photo is not yet available, assign a descriptive slug (`figures/<slug>.png`) so `\figorplaceholder{<slug>}{0.75}` renders a clean labeled placeholder box without blocking compilation.
   - Log every figure's provenance, source page/URL, license, and resolution notes in `FIGURE-SOURCES.md`.
3. **Verify External Facts & Citations:**
   - Verify every external physical constant, equation, cross-section, or literature claim against primary/authoritative sources (textbooks, lectures, IAEA, NIST, peer-reviewed DOI papers). Never fabricate citations or swap figures from uncited papers.

### Phase 3: Concise Factual Draft (`draft.md`)

Write a structured plain-Markdown factual draft (`draft.md`) tailored strictly to the rubric:

- **Conciseness is paramount:** Keep the **Introduction to 1–2 short paragraphs maximum**. Keep every body section compact and direct, covering 100% of rubric criteria with zero fluff.
- **Standard section structure** (adapt to match the specific rubric or lab vs. technical report type):
  - Cover Page Metadata
  - Abstract (single tight paragraph summarizing scope, key quantitative findings, and takeaway)
  - Introduction (and Objectives / Theory as required by rubric)
  - Apparatus & Materials / Methodology (for experimental lab reports; third person, past tense) or Core Technical Sections (for analytical/course reports)
  - Results & Discussion
  - Conclusion
  - References (citation keys `{key}` in exact order of first appearance)
- **Figure & Table Rules in Draft:**
  - Explicitly reference and explain every figure and table in the surrounding paragraph (`Figure 1 shows...`, `Table 1 compares...`).
  - Write **short captions** (a brief noun phrase or one short sentence maximum).
  - **No abbreviations** in section headings, subsection headings, figure captions, or table captions — always spell out full names.

### Phase 4: Mandatory Humanizer Editorial Pass (`draft-final.md`)

> **NON-NEGOTIABLE GATE:** Do not write a single paragraph or caption into `.tex` until `draft.md` has been edited through the `humanizer` skill into `draft-final.md`.

1. Apply every rule and all 26 pattern checks from `/Users/fsociety/.gemini/config/plugins/humanizer/skills/humanizer/SKILL.md` across `draft.md`, from cover title and abstract down to every figure caption and table footnote.
2. Read the rewritten prose back sentence by sentence:
   - Strip AI staging (*"Not X, but Y"*, one-line verdicts, *"at its core"*, staged run-ups), mechanical rhythm (forced triads, repeated sentence openings, em-dash chains), stock AI inflation (*"crucial"*, *"delve"*, *"intricate"*, *"landscape"*, *"pivotal"*, *"robust"*, *"showcase"*, *"underscore"*, *"serves as"*, *"boasts"*, shallow `"-ing"` commentary), and document meta-narration (*"The table below presents..."*).
   - Compare `draft-final.md` character-by-character against `draft.md` to confirm zero drift in numbers, units, equations, direct quotes, causal claims, and `{citation_keys}`.
3. Save the clean humanized text to `draft-final.md`.

### Phase 5: KAU LaTeX Typesetting (`<slug>.tex`)

Typeset `draft-final.md` verbatim into `<slug>.tex` based on [references/kau-report-template.tex](./references/kau-report-template.tex):

- **Cover Page:** Side-by-side `KAU_cropped.png` and `NucyLogo_cropped.png` at `height=1.55cm`, `King Abdulaziz University`, `Faculty of Engineering`, `Department of Nuclear Engineering`, Course, bold Title, Instructor, `Student: Omar Fatani`, `Student identification number: 2338450`, and Date, with `\hypersetup{pageanchor=false}` and `\thispagestyle{empty}`.
- **Roman Front Matter (`i, ii, ...`):** Abstract, `\tableofcontents`, `\listoffigures` (when figures exist), and `\listoftables` (when tables exist), with ragged-right TOC margins (`\@tocrmarg`).
- **Arabic Body (`1, 2, ...`):**
  - Clickable cross-references (`Figure~\ref{fig:...}`, `Table~\ref{tab:...}`, `Section~\ref{sec:...}`).
  - Two-argument captions whenever citing in a float: `\caption[Short caption without cite]{Short caption\cite{key}}` so front-matter lists never alter first-appearance citation numbering.
  - Superscript bracketed hyperlinked inline IEEE citations (`\cite{key}` $\to$ $^{\text{[1]}}$; `\citeinline{key}` $\to$ `[1]`), never placed directly after a math superscript.
  - `booktabs` tables (`\toprule`, `\midrule`, `\bottomrule`, no vertical rules).
  - If source code listings are required, pass `--with-hwlst` to `init_report.py` and `\usepackage{hwlst}`.
  - `\begin{thebibliography}{99}` ordered strictly by first appearance in the body, formatted in IEEE style with clickable `\doi{...}` / `\url{...}`.

### Phase 6: Compilation & Visual PDF Verification

1. **Compile cleanly with `latexmk`:**
   ```bash
   latexmk -pdf -g -interaction=nonstopmode <slug>.tex
   ```
2. **Run Automated Log & Visual Audit:**
   ```bash
   python3 ~/.gemini/config/plugins/report-drafter/skills/report-drafter/scripts/inspect_pdf.py \
     "<report_dir>/<slug>.pdf" --out-dir "/tmp/<slug>-preview"
   ```
   - Fix **all** compilation errors, undefined references, undefined citations, duplicate labels, and any overfull boxes $\ge 2\text{ pt}$, then recompile until `inspect_pdf.py` reports `CLEAN`.
3. **Visually Inspect Rendered Pages:**
   - Open the rendered page PNGs in `/tmp/<slug>-preview/` with `read_file` to verify cover page logo alignment, front-matter layout, figure sharpness and sizing, table fit within margins, equation formatting, and IEEE references before reporting completion to the user.
