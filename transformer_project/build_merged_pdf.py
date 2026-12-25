#!/usr/bin/env python3
"""
Merge the three Final-14 PDFs into ONE PDF in the exact order of the
student's project file, from Cover page to Bibliography:

  1  Cover page                                (printed separately, front of file)
  2  Physics Project title page                (printed separately, front of file)
  3  Certificate                               (Sheet 1, ruled side)
  4  Acknowledgement                           (Sheet 2, ruled side)
  5  Index                                     (Sheet 3, ruled side)
  6  Page 1  Introduction                      (Sheet 4, ruled side - already written)
  7  Page 2  Aim and Apparatus Required        (Sheet 5, ruled side)
  8  Page 3  Theory                            (Sheet 6, ruled side)
  9  Page 4  Theory (continued)                (Sheet 7, ruled side)
 10  Page 5  Practical Analysis                 (Sheet 8, ruled side)
 11  Page 6  Procedure                          (Sheet 9, ruled side)
 12  Circuit Diagram - Fig. 1                   (Sheet 10, BLANK side)
 13  Page 7  Observations                       (Sheet 10, ruled side)
 14  Graphs - Fig. 2                            (Sheet 11, BLANK side)
 15  Page 8  Calculations and Graphs            (Sheet 11, ruled side)
 16  Page 9  Result, Inference and Conclusion   (Sheet 12, ruled side)
 17  Flowchart Conclusion - Fig. 3              (Sheet 13, BLANK side)
 18  Page 10 Precautions and Sources of Error   (Sheet 13, ruled side)
 19  Page 11 Bibliography                       (Sheet 14, ruled side)

Blank sides with no diagram are left blank in the physical file and are
not shown as empty pages here, so the PDF reads in content order.
PDF bookmarks (outline) name every page with its sheet/side.

Run:  python3 transformer_project/build_merged_pdf.py
Output: transformer_project/final14/Complete_Project_Cover_to_Bibliography.pdf
"""
import os
import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
F14 = os.path.join(HERE, "final14")
OUT = os.path.join(F14, "Complete_Project_Cover_to_Bibliography.pdf")

COVER_PDF = os.path.join(F14, "Final14_COVER_TITLE_PRINT.pdf")
HAND_PDF = os.path.join(F14, "Final14_HANDWRITE_SIDES.pdf")
DIAG_PDF = os.path.join(F14, "Final14_DIAGRAMS_TO_PASTE.pdf")

# (source_pdf, source_page_index_0based, bookmark_title)
ORDER = [
    (COVER_PDF, 0, "Cover page (print separately - front of file)"),
    (COVER_PDF, 1, "Physics Project title page (print separately - front of file)"),
    (HAND_PDF, 0, "Certificate - Sheet 1 ruled side"),
    (HAND_PDF, 1, "Acknowledgement - Sheet 2 ruled side"),
    (HAND_PDF, 2, "Index - Sheet 3 ruled side"),
    (HAND_PDF, 3, "Page 1 Introduction - Sheet 4 ruled side (already written)"),
    (HAND_PDF, 4, "Page 2 Aim and Apparatus Required - Sheet 5 ruled side"),
    (HAND_PDF, 5, "Page 3 Theory - Sheet 6 ruled side"),
    (HAND_PDF, 6, "Page 4 Theory (continued) - Sheet 7 ruled side"),
    (HAND_PDF, 7, "Page 5 Practical Analysis - Sheet 8 ruled side"),
    (HAND_PDF, 8, "Page 6 Procedure - Sheet 9 ruled side"),
    (DIAG_PDF, 0, "Circuit Diagram Fig. 1 - Sheet 10 BLANK side"),
    (HAND_PDF, 9, "Page 7 Observations - Sheet 10 ruled side"),
    (DIAG_PDF, 1, "Graphs Fig. 2 - Sheet 11 BLANK side"),
    (HAND_PDF, 10, "Page 8 Calculations and Graphs - Sheet 11 ruled side"),
    (HAND_PDF, 11, "Page 9 Result, Inference and Conclusion - Sheet 12 ruled side"),
    (DIAG_PDF, 2, "Flowchart Conclusion Fig. 3 - Sheet 13 BLANK side"),
    (HAND_PDF, 12, "Page 10 Precautions and Sources of Error - Sheet 13 ruled side"),
    (HAND_PDF, 13, "Page 11 Bibliography - Sheet 14 ruled side"),
]


def build():
    merged = fitz.open()
    toc = []
    sources = {}
    for (src_path, src_page, title) in ORDER:
        if src_path not in sources:
            sources[src_path] = fitz.open(src_path)
        merged.insert_pdf(sources[src_path], from_page=src_page, to_page=src_page,
                          start_at=-1)
        toc.append([1, title, len(merged)])
    merged.set_toc(toc)
    merged.set_metadata({
        "title": "Class XII Physics Investigatory Project - Self-Designed Transformer (Complete, Cover to Bibliography)",
        "author": "Class XII Physics Investigatory Project",
        "subject": "CBSE Physics (042) 2026-27, Page 19, Suggested Investigatory Project No. 4 - "
                   "relation between output/input voltage ratio and turns ratio of a self-designed transformer",
        "keywords": "CBSE, Class XII, Physics, investigatory project, transformer, self-designed transformer",
    })
    merged.save(OUT, garbage=3, deflate=True)
    merged.close()
    for s in sources.values():
        s.close()
    print("Wrote", OUT, os.path.getsize(OUT), "bytes")


def verify():
    doc = fitz.open(OUT)
    print("Merged pages:", len(doc))
    for i, page in enumerate(doc, 1):
        first_lines = [ln.strip() for ln in page.get_text().splitlines() if ln.strip()][:2]
        print(f"p{i:02d}: {' / '.join(first_lines)[:110]}")
    print("Bookmarks:", len(doc.get_toc()))


if __name__ == "__main__":
    build()
    verify()
