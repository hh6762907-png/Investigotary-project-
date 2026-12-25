#!/usr/bin/env python3
"""
Build the short-project PDFs (10 punch sheets, one-side ruled):

  short/Short_Project_PRINT_PAGES.pdf     -> 7 pages to PRINT and paste on the BLANK sides
                                             (cover, title, certificate, acknowledgement,
                                              circuit diagram, graphs, flowchart)
  short/Short_Project_HANDWRITE_SIDES.pdf -> 10 pages of the RULED-side content (reading reference)

Run:  python3 transformer_project/build_short_pdf.py
"""
import os, re
import markdown
from xhtml2pdf import pisa

HERE = os.path.dirname(os.path.abspath(__file__))
SHORT = os.path.join(HERE, "short")
DIAG = os.path.join(HERE, "diagrams")
MD = os.path.join(SHORT, "SHORT_PROJECT_10_SHEETS.md")

PRINT_PDF = os.path.join(SHORT, "Short_Project_PRINT_PAGES.pdf")
HAND_PDF = os.path.join(SHORT, "Short_Project_HANDWRITE_SIDES.pdf")


# --------------------------------------------------------------------------- print pages
PRINT_CSS = """
@page { size: A4; margin: 0; }
body { font-family: Helvetica; font-size: 11pt; color: #111; margin: 0; padding: 0; }
.page { page-break-after: always; width: 210mm; height: 296mm; position: relative; }
.last { page-break-after: avoid; }

.cover { text-align: center; padding: 30mm 22mm 18mm 22mm; }
.cover .school { font-size: 21pt; font-weight: bold; letter-spacing: 1.5pt; line-height: 1.7; }
.cover .school2 { font-size: 17pt; font-weight: bold; letter-spacing: 1.2pt; line-height: 1.6; }
.cover .proj { font-size: 20pt; font-weight: bold; text-decoration: underline; margin-top: 34mm; letter-spacing: 1.5pt; }
.cover .topic { font-size: 18pt; font-weight: bold; text-decoration: underline; margin-top: 26mm; letter-spacing: 0.6pt; }
.cover .by { margin-top: 52mm; text-align: left; margin-left: 24mm; font-size: 14pt; font-weight: bold; line-height: 2.3; }
.cover .by u { text-decoration: underline; }
.cover .to { font-size: 14pt; font-weight: bold; text-decoration: underline; margin-top: 48mm; letter-spacing: 0.3pt; }

.titlepage { text-align: center; padding: 55mm 20mm 0 20mm; }
.titlepage .big { font-size: 46pt; font-weight: bold; color: #c0392b; line-height: 1.25; letter-spacing: 2pt; }
.titlepage .info { margin-top: 60mm; font-size: 16pt; line-height: 2.1; color: #1a5276; }
.titlepage .info b { color: #1a5276; }

.section { padding: 26mm 24mm 0 24mm; }
.section h1 { text-align: center; font-size: 34pt; color: #c0392b; margin-bottom: 20mm; letter-spacing: 1.5pt; }
.section p { font-size: 12.5pt; line-height: 1.85; text-align: justify; margin: 0 0 7mm 0; }
.section .sig { font-size: 12.5pt; line-height: 2.2; margin-top: 16mm; text-align: left; }
.section .sig2 { font-size: 12.5pt; line-height: 2.2; margin-top: 10mm; text-align: left; }

.figpage { text-align: center; padding: 14mm 10mm 0 10mm; }
.figpage h1 { font-size: 20pt; color: #123a73; margin: 0 0 3mm 0; }
.figpage p.sub { font-size: 10.5pt; font-style: italic; color: #444; margin: 0 0 5mm 0; }
.figpage img { max-width: 100%; }
.figpage p.cap { font-size: 10pt; font-style: italic; color: #333; margin-top: 4mm; }
"""

COVER = """
<div class="page cover">
  <div class="school">[YOUR SCHOOL NAME]</div>
  <div class="school2">SENIOR SECONDARY SCHOOL</div>
  <div class="proj">INVESTIGATORY PROJECT</div>
  <div class="topic">TOPIC — SELF-DESIGNED TRANSFORMER</div>
  <div class="by">
    SUBMITTED BY — <u>[Your Name]</u><br/>
    CLASS — <u>XII (SCIENCE)</u><br/>
    SUBJECT — <u>PHYSICS</u>
  </div>
  <div class="to">SUBMITTED TO — [TEACHER'S NAME]</div>
</div>
"""

TITLE = """
<div class="page titlepage">
  <div class="big">Physics<br/>Project</div>
  <div class="info">
    <b>Name:</b> [Your Name]<br/>
    <b>Class:</b> XII (Science)<br/>
    <b>Roll No.:</b> [Roll No.]<br/>
    <b>School:</b> [Your School Name]
  </div>
</div>
"""

CERT = """
<div class="page section">
  <h1>Certificate</h1>
  <p>This is to certify that <b>[Your Name]</b>, a student of Class <b>XII (Science)</b>, has successfully
  completed the investigatory project on the topic <b>&ldquo;Self-Designed Transformer&rdquo;</b> in partial
  fulfilment of the requirements of the <b>CBSE Senior Secondary Physics (042) Practical Examination</b>,
  session <b>2026&ndash;27</b>.</p>
  <p>The project has been carried out under the guidance and supervision of <b>[Teacher's Name]</b>, and the
  work is the result of the student's own efforts.</p>
  <div class="sig">
    Date: ____________________<br/><br/>
    Signature of Student: ____________________<br/><br/>
    Signature of Teacher: ____________________
  </div>
  <div class="sig2">
    Signature of Principal / School Seal: ____________________
  </div>
</div>
"""

ACK = """
<div class="page last section">
  <h1>Acknowledgement</h1>
  <p>I would like to express my sincere gratitude to my Physics teacher, <b>[Teacher's Name]</b>, for their
  valuable guidance, constant encouragement and support throughout this project. Their suggestions helped me
  at every stage &mdash; from selecting the topic to completing the experiment and preparing the report.</p>
  <p>I am also thankful to our Principal, <b>[Principal's Name]</b>, for providing the laboratory facilities
  and the opportunity to work on this project.</p>
  <p>I extend my thanks to my parents and classmates for their cooperation, and to the NCERT Physics textbook,
  the CBSE Physics Curriculum 2026&ndash;27 and the laboratory manuals that served as references.</p>
  <div class="sig">
    Signature of Student: ____________________
  </div>
</div>
"""


def fig_page(img, title, sub, cap, width_mm):
    return f"""
<div class="page figpage">
  <h1>{title}</h1>
  <p class="sub">{sub}</p>
  <img src="{img}" width="{width_mm}mm"/>
  <p class="cap">{cap}</p>
</div>
"""


FIG1 = fig_page(os.path.join(DIAG, "fig1_transformer_circuit.png"),
                "CIRCUIT DIAGRAM",
                "Copy or paste this printed diagram on the blank side of Sheet 5.",
                "Fig. 1 — Circuit diagram of the self-designed transformer (A.C. source, ammeter, "
                "laminated soft-iron core, primary coil N<sub>p</sub>, secondary coil N<sub>s</sub>, "
                "load (lamp), voltmeter).", 165)

FIG2 = fig_page(os.path.join(DIAG, "fig2_relation_graphs.png"),
                "GRAPHS",
                "Copy or paste this printed diagram on the blank side of Sheet 6.",
                "Fig. 2 — (i) V<sub>s</sub> versus V<sub>p</sub> (slope = 0.45 = K<sub>1</sub>) and "
                "(ii) (V<sub>s</sub>/V<sub>p</sub>) versus (N<sub>s</sub>/N<sub>p</sub>) "
                "(slope = 0.90 = K).", 178)

FIG3 = fig_page(os.path.join(DIAG, "fig3_flowchart_conclusion.png"),
                "FLOWCHART CONCLUSION",
                "Copy or paste this printed diagram on the blank side of Sheet 7.",
                "Fig. 3 — Flowchart conclusion: factors verified for the self-designed transformer.", 140)


def build_print_pages():
    doc = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
           '<title>Short Project — printed pages to paste</title>'
           f'<style>{PRINT_CSS}</style></head><body>'
           + COVER + TITLE + CERT + ACK + FIG1 + FIG2 + FIG3 +
           '</body></html>')
    with open(PRINT_PDF, "wb") as fh:
        st = pisa.CreatePDF(doc, dest=fh, encoding="utf-8")
    if st.err:
        raise SystemExit(f"PRINT PDF failed: {st.err}")
    print("Wrote", PRINT_PDF, os.path.getsize(PRINT_PDF), "bytes")


# --------------------------------------------------------------------------- handwrite reference
HAND_CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: Helvetica; font-size: 10pt; line-height: 1.5; color: #111; }
h1 { font-size: 17pt; text-align: center; margin: 4pt 0 2pt 0; }
h2 { font-size: 13pt; color: #123a73; border-bottom: 1.4pt solid #1f4e9c;
     padding-bottom: 2pt; margin-top: 12pt; margin-bottom: 6pt; }
h3 { font-size: 11pt; color: #123a73; margin-top: 8pt; margin-bottom: 4pt; }
p { margin: 4pt 0; }
ul, ol { margin: 4pt 0 4pt 14pt; padding-left: 10pt; }
li { margin: 2pt 0; }
table { width: 100%; margin: 6pt 0 10pt 0; font-size: 9pt; }
th, td { border: 0.7pt solid #555; padding: 3.5pt 5pt; text-align: left; }
th { background-color: #eef2f9; font-weight: bold; }
blockquote { border-left: 2.5pt solid #b03a2e; margin: 5pt 0; padding: 3pt 8pt;
             background-color: #fdf6f5; color: #222; }
hr { border: none; border-top: 0.6pt solid #bbb; margin: 10pt 0; }
.page { page-break-before: always; }
.pagefirst { page-break-before: avoid; }
"""


def build_handwrite_reference():
    """Extract the 'PART B — WHAT TO WRITE ON THE 10 RULED SIDES' section and render it as a PDF."""
    src = open(MD, encoding="utf-8").read()
    start = src.index("# PART B — WHAT TO WRITE ON THE 10 RULED SIDES")
    body_md = src[start:]

    # Drop the PART A / printed-pages block; prepend a small header
    header = ("# SHORT PROJECT — HANDWRITING REFERENCE (RULED SIDES 1–10)\n\n"
              "*Copy each page below into your ruled side by hand. "
              "Fill in [bracketed] placeholders with your own details.*\n\n---\n\n")
    html_body = markdown.markdown(header + body_md, extensions=["tables", "fenced_code"])

    # Start every 'Ruled Side N' section on a fresh page
    parts = re.split(r'(?=<h2>Ruled Side\s)', html_body)
    wrapped = []
    for i, part in enumerate(parts):
        cls = "pagefirst" if i == 0 else "page"
        wrapped.append(f'<div class="{cls}">{part}</div>')
    body = "\n".join(wrapped)

    # Add the sheet map table at the top (extract from the top of the md)
    map_start = src.index("## Sheet map")
    map_end = src.index("**Print file:**")
    map_md = src[map_start:map_end]
    map_html = markdown.markdown(map_md, extensions=["tables"])

    doc = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
           '<title>Short Project — handwriting reference (ruled sides)</title>'
           f'<style>{HAND_CSS}</style></head><body>'
           f'<div class="pagefirst">{map_html}</div>' + body + '</body></html>')
    with open(HAND_PDF, "wb") as fh:
        st = pisa.CreatePDF(doc, dest=fh, encoding="utf-8",
                            link_callback=lambda uri, rel: os.path.join(HERE, uri))
    if st.err:
        raise SystemExit(f"HANDWRITE PDF failed: {st.err}")
    print("Wrote", HAND_PDF, os.path.getsize(HAND_PDF), "bytes")


if __name__ == "__main__":
    os.makedirs(SHORT, exist_ok=True)
    build_print_pages()
    build_handwrite_reference()
