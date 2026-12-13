# Academic & Lab Report Rules (`report-drafter`)

1. **Always Activate `report-drafter` + `humanizer` for Reports:**
   - Whenever the user asks to create, draft, write, format, revise, or compile a lab report, course report, technical report, or academic PDF report, you **MUST** read and follow the `report-drafter` skill (`~/.gemini/config/plugins/report-drafter/skills/report-drafter/SKILL.md`) **and** the `humanizer` skill (`~/.gemini/config/plugins/humanizer/skills/humanizer/SKILL.md`).
2. **Mandatory Humanizer Pass on All Report Text:**
   - Never typeset raw AI-drafted prose into LaTeX. Every abstract, paragraph, list item, figure caption, table title, and table note must undergo a dedicated editorial pass using the `humanizer` plugin (`draft.md` -> humanized `draft-final.md` -> `<report>.tex`) while preserving all numbers, units, equations, direct quotations, and citation keys verbatim.
3. **Consistent KAU House Format & Verified Compilation:**
   - Use Omar Fatani's standard King Abdulaziz University cover page with side-by-side alpha-cropped university (`KAU_cropped.png`) and department (`NucyLogo_cropped.png`) logos sourced from `/Users/fsociety/Desktop/Uni/UniLogos/`, Roman-numeral front matter (Abstract, Table of Contents, List of Figures/Tables), concise body sections, spelled-out headings and short captions (no abbreviations in headings or captions), superscript hyperlinked IEEE citations ordered by first appearance, and clean `latexmk -pdf` compilation verified visually page-by-page.
