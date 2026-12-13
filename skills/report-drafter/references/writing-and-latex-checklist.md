# Writing Standards & LaTeX House Checklist

Consult this checklist before converting `draft-final.md` into `<slug>.tex` and before delivering the compiled PDF.

---

## 1. Student & University Defaults

- **University**: `King Abdulaziz University`
- **Faculty**: `Faculty of Engineering`
- **Department**: `Department of Nuclear Engineering` (adjust only if the course belongs to another department and the rubric expects that department on the cover)
- **Student**: `Omar Fatani` (full legal/homework form when requested: `Omar Reda H Fatani`)
- **Student identification number**: `2338450`
- **Logos**:
  - Source folder: `/Users/fsociety/Desktop/Uni/UniLogos/`
    - University logo: `KAU_transparent.png` -> alpha-cropped to `KAU_cropped.png`
    - Department logo: `NucyLogo_transparent.png` -> alpha-cropped to `NucyLogo_cropped.png`
  - **Why alpha-cropping is mandatory**: `NucyLogo_transparent.png` (`1536x1024`) has wide transparent margins around its `1361x392` artwork. Always run `init_report.py` so both logos sit side-by-side at matched visual height `1.55cm`.

---

## 2. Content & Prose Standards

1. **Conciseness First**:
   - Omar strongly prefers compact, high-signal reports with zero filler.
   - **Introduction**: 1–2 short paragraphs maximum.
   - **Body sections**: Short, direct paragraphs covering every rubric requirement without repeating background or over-explaining elementary concepts.
2. **Mandatory Humanizer Pass (`humanizer` plugin)**:
   - Read `~/.gemini/config/plugins/humanizer/skills/humanizer/SKILL.md`.
   - Write the initial factual draft in `draft.md`, then edit **every sentence, abstract, bullet point, heading, figure caption, table title, and table note** using the `humanizer` skill into `draft-final.md`.
   - Eliminate all 26 AI writing tells: *Not-X-but-Y* contrasts, dramatic one-line closers, sayings that sound deep, staged run-ups, forced triads, mechanical repeated sentence openings, em-dash chains, stacked hedges ("could potentially"), stock AI words ("crucial", "delve", "intricate", "landscape", "pivotal", "robust", "showcase", "underscore", "serves as", "boasts"), shallow `-ing` tails (", highlighting..."), decorative bolding, and meta-narration ("The table below presents...").
   - Protect every numerical value, unit, uncertainty, chemical/nuclear formula, direct quotation, and citation key verbatim.
3. **Tense & Voice**:
   - Use **third person, past tense** for experimental procedures and observations performed in a lab session (*"The sample was placed..."*, *"Count rates were recorded..."*), unless the rubric specifies otherwise.
   - Use plain third-person present tense for established physical properties, laws, and mathematical definitions.
4. **No Abbreviations in Headings or Captions**:
   - Spell out full terms in every `\section`, `\subsection`, `\subsubsection`, figure `\caption` (both `[short]` and `{long}`), and table `\caption`.
   - Example: write `Stopping and Range of Ions in Matter` or `Scanning Electron Microscopy`, never `SRIM` or `SEM`, in headings and captions.
5. **Short Figure & Table Captions**:
   - Captions must be a brief noun phrase or at most one short sentence. Never write multi-sentence descriptive paragraphs inside `\caption{...}`.
6. **Mandatory Inline Cross-References**:
   - Every figure and table must be explicitly referenced and explained in the nearby body text (`Figure~\ref{fig:...}`, `Table~\ref{tab:...}`, `Equation~\eqref{eq:...}`). Never include an unreferenced float.

---

## 3. Citations & Provenance

1. **IEEE Format Ordered by First Appearance**:
   - Citations are numbered `[1]`, `[2]`, ... strictly in the order they **first appear in the body text**.
   - Inline citations render as superscript bracketed hyperlinks (`\textsuperscript{[1]}`) via the template's `@cite` macro. Use `\citeinline{key}` only when grammar requires an on-the-line noun (`"reproduced from [4]"`).
   - Format `\bibitem{key}` entries in IEEE style: author initials + surname, quoted article/lecture title, italicized journal/book title, volume, issue, page numbers or article number, year, and clickable `\doi{...}` or `[Online]. Available: \url{...}` with access date when applicable.
2. **Protect First-Appearance Order Against List of Figures / Tables**:
   - Always use the two-argument caption form whenever a caption carries a citation:
     ```latex
     \caption[Irradiation swelling of uranium alloys against burnup]%
             {Irradiation swelling of uranium alloys against burnup\cite{lecFuels}}
     ```
   - The optional `[short]` argument feeds `\listoffigures` / `\listoftables` without `\cite{...}`, preventing front-matter lists from hijacking citation `[1]`!
3. **Figure Provenance Log (`FIGURE-SOURCES.md`)**:
   - Whenever figures are extracted from course PDFs, papers, open repositories, or drawn in TikZ/Python, record each figure's filename, exact source/page, resolution notes, and license/status in `FIGURE-SOURCES.md`.
   - Never substitute a figure from a different paper than the one cited.

---

## 4. LaTeX Pitfalls & Compilation QA

- **Citation after math superscript**: Never place `\cite{...}` immediately after a math superscript (`19.05\,g/cm$^3$\cite{rsc}` renders as a garbled double exponent). Place `\cite` on an earlier noun or at the end of the clause.
- **Fragile macros in captions**: Never use `\nobreakdash` inside `\caption{...}` (breaks `.lof`). Use regular hyphens in captions and `$\alpha$\nobreakdash-uranium` only in running body text.
- **Tables**: Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) with zero vertical rules. Wrap wide tables in `tabularx{\textwidth}{...}` so they never overflow margins.
- **Code listings**: When a report requires source code listings, copy `references/hwlst.sty` into the report folder and `\usepackage{hwlst}` (from `Durex`), using `\lstinputlisting` or `lstlisting` with non-copyable line numbers.
- **Compilation & Visual Inspection**:
  1. Run `latexmk -pdf -g -interaction=nonstopmode <slug>.tex`.
  2. Run `python3 ~/.gemini/config/plugins/report-drafter/skills/report-drafter/scripts/inspect_pdf.py <slug>.pdf --out-dir /tmp/<slug>-pages`.
  3. Confirm **0 errors**, **0 undefined references/citations**, **0 multiply-defined labels**, and resolve any significant overfull boxes.
  4. Visually inspect the rendered PNG pages in `/tmp/<slug>-pages/` using `read_file` to verify cover logo balance, Roman/Arabic pagination, figure sharpness, table alignment, and bibliography formatting before presenting the PDF.
