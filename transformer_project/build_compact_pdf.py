#!/usr/bin/env python3
"""
Build the 4-pages-to-print PDF for the COMPACT 10-side project (5 punch sheets,
both sides). Those 4 pages are: Cover, Decorative title, Certificate, Acknowledgement.

Run:  python3 transformer_project/build_compact_pdf.py
Output: transformer_project/compact/Compact_Manuscript_10_Sides_PRINT.pdf
"""
import os
from xhtml2pdf import pisa

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(HERE, "compact", "Compact_Manuscript_10_Sides_PRINT.pdf")

CSS = """
@page { size: A4; margin: 0; }
body { font-family: Helvetica; font-size: 11pt; color: #111; margin: 0; padding: 0; }
.page { page-break-after: always; width: 210mm; height: 296mm; position: relative; }
.last { page-break-after: avoid; }

/* ---------- COVER ---------- */
.cover { text-align: center; padding: 30mm 22mm 18mm 22mm; }
.cover .school { font-size: 21pt; font-weight: bold; letter-spacing: 1.5pt; line-height: 1.7; }
.cover .school2 { font-size: 17pt; font-weight: bold; letter-spacing: 1.2pt; line-height: 1.6; }
.cover .proj { font-size: 20pt; font-weight: bold; text-decoration: underline; margin-top: 34mm; letter-spacing: 1.5pt; }
.cover .topic { font-size: 18pt; font-weight: bold; text-decoration: underline; margin-top: 26mm; letter-spacing: 0.6pt; }
.cover .by { margin-top: 52mm; text-align: left; margin-left: 24mm; font-size: 14pt; font-weight: bold; line-height: 2.3; }
.cover .by u { text-decoration: underline; }
.cover .to { font-size: 14pt; font-weight: bold; text-decoration: underline; margin-top: 48mm; letter-spacing: 0.3pt; }

/* ---------- DECORATIVE TITLE ---------- */
.titlepage { text-align: center; padding: 55mm 20mm 0 20mm; }
.titlepage .big { font-size: 46pt; font-weight: bold; color: #c0392b; line-height: 1.25; letter-spacing: 2pt; }
.titlepage .info { margin-top: 60mm; font-size: 16pt; line-height: 2.1; color: #1a5276; }
.titlepage .info b { color: #1a5276; }

/* ---------- CERTIFICATE / ACK ---------- */
.section { padding: 26mm 24mm 0 24mm; }
.section h1 { text-align: center; font-size: 34pt; color: #c0392b; margin-bottom: 20mm; letter-spacing: 1.5pt; }
.section p { font-size: 12.5pt; line-height: 1.85; text-align: justify; margin: 0 0 7mm 0; }
.section .sig { font-size: 12.5pt; line-height: 2.2; margin-top: 16mm; text-align: left; }
.section .sig2 { font-size: 12.5pt; line-height: 2.2; margin-top: 10mm; text-align: left; }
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

def build():
    doc = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
           '<title>Compact 10-side manuscript — printed pages</title>'
           f'<style>{CSS}</style></head><body>'
           + COVER + TITLE + CERT + ACK + '</body></html>')
    with open(PDF, "wb") as fh:
        st = pisa.CreatePDF(doc, dest=fh, encoding="utf-8")
    if st.err:
        raise SystemExit(f"PDF failed: {st.err}")
    print("Wrote", PDF, os.path.getsize(PDF), "bytes")

if __name__ == "__main__":
    build()
