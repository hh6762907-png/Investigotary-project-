# Class XII Physics Investigatory Project — Self-Designed Transformer

**CBSE Physics (042) Curriculum 2026–27 — Page 19, Suggested Investigatory Project No. 4**
*"To investigate the relation between the ratio of (i) output and input voltage and (ii) number of turns in the secondary coil and primary coil of a self-designed transformer."*

## Contents

| File | What it is |
|------|-----------|
| `CLASS12_PHYSICS_INVESTIGATORY_PROJECT_SELF_DESIGNED_TRANSFORMER.md` | Full page-by-page handwriting manuscript (copy into notebook by hand) |
| `Class12_Physics_Investigatory_Project_Self_Designed_Transformer.pdf` | Printable PDF of the same manuscript (for reference / printing) |
| `diagrams/fig1_transformer_circuit.png` | Circuit diagram of the self-designed transformer |
| `diagrams/fig2_relation_graphs.png` | Graphs: (i) Vₛ vs Vₚ, (ii) (Vₛ/Vₚ) vs (Nₛ/Nₚ) |
| `diagrams/fig3_flowchart_conclusion.png` | Flowchart conclusion |
| `build_pdf.py` | Rebuilds the PDF from the markdown (`python3 transformer_project/build_pdf.py`) |

## Order of sections (same as the school's official file format)

Cover → Decorative page → Certificate → Acknowledgement → Index → Introduction & Aim → Apparatus → Theory → Practical Analysis → Procedure → Circuit Diagram → Observations & Calculations → Graphs → Result & Inference → Flowchart Conclusion → Precautions → Sources of Error → Bibliography

## Placeholders to fill in by hand
`[Your Name]`, `[Roll No.]`, `[Teacher's Name]`, `[Principal's Name]`, `[Your School Name]`

## Note
The observation tables contain **realistic sample readings** (kept internally consistent: K ≈ 0.90). Replace them with your actual lab readings if you perform the experiment; the conclusion stays the same.

## Short version — 10 punch sheets (one-side ruled, blank side for printouts)

- `short/SHORT_PROJECT_10_SHEETS.md` — sheet map + what to write on each ruled side
- `short/Short_Project_PRINT_PAGES.pdf` — **7 pages to PRINT and paste on the blank sides**
  (cover, "Physics Project" title, certificate, acknowledgement, circuit diagram, graphs, flowchart)
- `short/Short_Project_HANDWRITE_SIDES.pdf` — the 10 ruled-side pages to copy by hand (reading reference)
- `build_short_pdf.py` — rebuilds both PDFs

### Sheet map (10 punch sheets, both sides used)

| Sheet | Blank side (front) -> PRINT & PASTE | Ruled side (back) -> WRITE BY HAND |
|:---:|---|---|
| 1 | Cover page | Index |
| 2 | "Physics Project" title page | Page 1 — Introduction and Aim |
| 3 | Certificate | Page 2 — Apparatus Required and Theory |
| 4 | Acknowledgement | Page 3 — Theory (continued) |
| 5 | Circuit diagram (fig1) | Page 4 — Objective and Procedure (Part A) |
| 6 | Graphs (fig2) | Page 5 — Procedure (Part B) |
| 7 | Flowchart conclusion (fig3) | Page 6 — Observations (Table 1) |
| 8 | *(blank spare)* | Page 7 — Observations (Table 2) and Calculation |
| 9 | *(blank spare)* | Page 8 — Result and Inference |
| 10 | *(blank spare)* | Page 9 — Precautions, Sources of Error and Bibliography |

## ⭐ Optimized for the student's own handwriting (USE THIS ONE)

Measured from the student's written Page 1 photo (`optimized/my_page1_written.jpg`):
one ruled side fits ~20 lines (big letters, ~55 characters/line). The earlier
`short/` handwriting pages had up to 337 words per page and would overflow —
**do not use `short/Short_Project_HANDWRITE_SIDES.pdf` for copying.**

- `optimized/Optimized_HANDWRITE_SIDES.pdf` — 10 ruled-side pages drawn like the real
  punch sheet, each already broken into the exact lines to write (max 21 lines/side).
  Page 1 in it is a replica of the already-written page — **do not rewrite it**.
- `optimized/Optimized_PRINT_PAGES.pdf` — 7 pages to print & paste on blank sides
  (cover, title, certificate, acknowledgement, circuit, graphs, flowchart).
- `optimized/OPTIMIZED_FOR_MY_WRITING.md` — same content as text + sheet map + Page 1 correction.
- `build_optimized_pdf.py` — rebuilds the optimized files.

### Optimized sheet map (10 punch sheets)

| Sheet | Blank side (front) -> PRINT & PASTE | Ruled side (back) -> WRITE BY HAND |
|:---:|---|---|
| 1 | Cover page | Index |
| 2 | "Physics Project" title page | Page 1 — Introduction (already written) |
| 3 | Certificate | Page 2 — Aim and Apparatus Required |
| 4 | Acknowledgement | Page 3 — Theory |
| 5 | *(leave blank)* | Page 4 — Practical Analysis |
| 6 | Circuit diagram (Fig. 1) | Page 5 — Procedure |
| 7 | *(leave blank)* | Page 6 — Observations (Tables 1 & 2) |
| 8 | Graphs (Fig. 2) | Page 7 — Calculations and Graphs |
| 9 | *(leave blank)* | Page 8 — Result, Inference and Conclusion |
| 10 | Flowchart conclusion (Fig. 3) | Page 9 — Precautions, Sources of Error, Bibliography |

## FINAL structure — 14 punch sheets (corrected as per student)

- **Ruled side = handwriting only** (certificate, acknowledgement, index, bibliography
  included — all written by hand). 14 ruled sides total.
- **Blank side = diagrams only** (draw/paste). Circuit diagram on Sheet 10 blank side,
  graphs on Sheet 11 blank side, flowchart on Sheet 13 blank side. All other blank
  sides stay blank. NO cover/title/certificate/acknowledgement on blank sides.
- **Cover page + "Physics Project" title page = printed separately** (not handwritten),
  kept at the front of the file before Sheet 1.

Files in `final14/`:
- `Final14_HANDWRITE_SIDES.pdf` — 14 ruled-side pages, exact lines to write (max 21 lines/side)
- `Final14_DIAGRAMS_TO_PASTE.pdf` — 3 diagram pages for blank sides of Sheets 10, 11, 13
- `Final14_COVER_TITLE_PRINT.pdf` — cover + title page to print separately
- `FINAL14_FOR_MY_WRITING.md` — text + sheet map
- `my_page1_written.jpg` — student's already-written Introduction page (use as Sheet 4, do not rewrite)
- Builder: `build_final14_pdf.py`

**This supersedes the `optimized/` and `short/` sheet maps.** Do not use their handwriting PDFs.

## Complete merged PDF (Cover to Bibliography, file order)

- `final14/Complete_Project_Cover_to_Bibliography.pdf` — ONE 19-page PDF merging the
  cover/title print pages, 14 handwriting sides and 3 diagram pages in exact file order
  (diagrams sit between Procedure→Observations, Observations→Calculations, and
  Result→Precautions, i.e. on blank sides of Sheets 10, 11 and 13), with bookmarks.
- Builder: `build_merged_pdf.py`
