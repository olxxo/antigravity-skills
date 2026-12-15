---
name: textbook-review-pdf
description: >-
  Generate publication-grade academic chapter or multi-chapter review lecture
  notes (PDF) from textbook PDFs (both text-layer and scanned), featuring a
  LaTeX-styled layout, KaTeX math rendering, theorem/definition/pitfall/comment
  callout boxes, booktabs comparison tables, selected textbook exercise
  solutions, and an exam checklist. Use this skill whenever the user asks to
  create a structured review lecture note, chapter summary, or comprehensive
  study guide PDF based on a textbook or course handout.
---

# Textbook Review Lecture Notes PDF Workflow

Produces a LaTeX-styled academic review PDF modeled on university mathematics/STEM lecture notes (A4, running headers/footers, KaTeX Computer Modern math, color-coded callout boxes, booktabs tables, verified TOC page numbers, and selected textbook exercise solutions).

## Prerequisites

- **Python** with `pypdf` (for slicing scanned or large textbook PDFs).
- **Google Chrome** (or Microsoft Edge) installed on Windows for headless HTML-to-PDF rendering with KaTeX CDN.

## Step-by-Step Workflow

### 1. Inspect and Slice the Source Textbook PDF

1. Inspect the source PDF (page count, text layer availability, outline) using [slice_pdf.py](./scripts/slice_pdf.py) (paths below are relative to this skill's directory):
   ```powershell
   python "<skill_dir>\scripts\slice_pdf.py" inspect "<source_pdf>"
   ```
2. If the PDF is scanned (no text layer) or large (>30 pages):
   - First slice the Table of Contents (e.g., PDF pages 1–10) into `<scratch_dir>\toc.pdf` and inspect via `read_file` to determine the exact **page offset** (`PDF_page = book_page + offset`) and target chapter/exercise page ranges.
   - Slice the target chapter(s) and exercise pages into 8–15 page chunks in `<scratch_dir>` using `slice_pdf.py slice`:
     ```powershell
     python "<skill_dir>\scripts\slice_pdf.py" slice "<source_pdf>" "<out_pdf>" --book-pages "102-109" --offset 8
     ```
   - Read exercise chunks directly via `read_file`. For multi-chapter synthesis (30+ theory pages), delegate theory extraction to a `research` subagent so it returns an exact inventory of definition numbers, theorem/corollary numbers, proof skeletons, and notable examples without bloating the main context.

### 2. Design the Academic Content Structure (Flexible Blueprint)

Match the textbook's exact numbering, notation (e.g., $\boldsymbol{\theta}$, $E$, $\mathrm{r}(A)$, $|A|$), and pedagogical depth. **Adapt sections freely to the material**: treat the 7-part layout below as a starting blueprint rather than a rigid template—actively add specialized sections (e.g., geometric intuition, algorithm walkthroughs, formula derivations, historical/application notes, concept comparison matrices) or merge/omit sections that do not fit the chapter(s) or the user's request, with no page-count cap.

1. **Title Block (`.title-block`)**: Chapter/range title, textbook bibliographic line (title, authors, publisher), and one-line coverage summary.
2. **Knowledge Overview (`.overview-box`)**: 3–4 numbered points condensing the chapter(s)' core logical storyline.
3. **Table of Contents (`.toc-box`)**: Section list with dotted leaders and page numbers (placeholder numbers on first pass; synced to exact rendered pages in Step 5).
4. **Core Theory Review (numbered `h2`/`h3` sections)**:
   - Core definitions & theorems in `.def-box`.
   - Proof skeletons, structural identities, and problem-solving templates in `.trick-box`.
   - High-frequency misconceptions & counterexamples in `.warn-box`.
   - Method comparisons, formula cheat sheets, and criteria lookups in `table.booktabs` with `.table-caption`.
5. **Cross-Chapter Synthesis *(for multi-chapter reviews)***: Equivalent propositions (`.two-col-list`) and master inequality/formula summaries bridging chapters.
6. **Selected Classic & Interesting Textbook Exercises**:
   - Select 6–9 representative problems (e.g., 6–7 for a single chapter, 3 per chapter for a 3-chapter synthesis) covering diverse techniques and conceptual insights.
   - Mathematically verify every calculation, determinant, matrix product, and proof step before writing.
   - Format each problem with `.problem-block`, `.problem-title`, full derivation/proof ending with `<span class="qed">$\square$</span>` (wrapped in `class="clearfix"` when following a display equation), and a green `.comment-box` (`点评：`) highlighting the underlying insight or cross-chapter link.
7. **Exam Quick-Check & Self-Test List**: 5–6 concise, high-impact heuristics and sanity-check rules.

### 3. Author HTML from the Boilerplate Template

1. Start from [template.html](./resources/template.html) and write the populated HTML to `<scratch_dir>\<ascii_name>.html`.
2. **KaTeX Safety Rules**:
   - Use `$ ... $` for inline math and `$$ ... $$` for display math.
   - Avoid unsupported LaTeX packages/macros such as `\reflectbox` or `\iddots`; use `\text{⋰}` for anti-diagonal dots.
   - Escape literal `<` / `>` in HTML prose if adjacent to letters, and verify every matrix/cases environment closes cleanly.
3. **Header & Layout Rules**:
   - Update `@top-left` and `@top-right` strings in `@page` to match the chapter title and topic. Keep `white-space: nowrap` on `@top-left` and `@top-right` and keep `@top-center` with `content: ""` so the top rule spans cleanly without wrapping.
   - Keep `break-inside: avoid` on callout boxes and tables, and `break-after: avoid` on headings and `.problem-title`.

### 4. Render PDF via Headless Chrome

Run [render_pdf.ps1](./scripts/render_pdf.ps1) (requires `BypassSandbox: true` on Windows so headless Chrome/Edge can fetch KaTeX CDN fonts/CSS and write the PDF):

```powershell
powershell -ExecutionPolicy Bypass -File "<skill_dir>\scripts\render_pdf.ps1" -HtmlPath "<scratch_dir>\<ascii_name>.html" -OutputPdf "<final_pdf_path>"
```

*Note*: The script renders to an ASCII temporary PDF path first and then copies to `-OutputPdf`, avoiding Windows codepage issues with Chinese characters in Chrome's `--print-to-pdf` flag.

### 5. Mandatory Visual Verification & TOC Sync

Never skip this verification loop:

1. Inspect the rendered PDF with `read_file` (or inspect key pages + check page count).
2. Verify all 5 quality gates:
   - **Running headers/footers**: Left/right header text sits on a single line with a continuous rule; centered page numbers appear on every page.
   - **Zero KaTeX errors**: No raw `\begin{...}` or red error text anywhere.
   - **Exact TOC page numbers**: Every page number listed in `.toc-box` matches the actual rendered page of that `h2` section.
   - **QED & box alignment**: No floating `$\square$` colliding with `.comment-box` borders.
   - **Balanced pagination**: No 1–3 line trailing orphan page at the end (if present, adjust body `line-height` slightly, e.g., `1.62` → `1.58`, or tighten block margins by `1pt`).
3. If any check fails, edit the HTML, re-run `render_pdf.ps1`, and re-verify the affected pages.

### 6. Final Delivery

Copy the verified PDF with a clear filename (e.g., `第4章_矩阵的特征值与特征向量_完整复习讲义.pdf`) to the conversation artifact directory and any user-configured workspace directory, and provide clickable `file:///` links in the final response.
