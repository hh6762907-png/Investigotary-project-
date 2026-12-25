#!/usr/bin/env python3
"""
Build the printable PDF of the Class XII Physics Investigatory Project
(Self-Designed Transformer) from the Markdown manuscript.

Run from anywhere:
    python3 transformer_project/build_pdf.py
Outputs (inside transformer_project/):
    project_manuscript.html
    Class12_Physics_Investigatory_Project_Self_Designed_Transformer.pdf

NOTE: We use xhtml2pdf with the built-in Helvetica font (no @font-face), so
Unicode math glyphs are avoided in the Markdown. Subscripts are written as
<sub> tags and get rendered as real subscripts.
"""
import os, re, shutil
import markdown
from xhtml2pdf import pisa

HERE = os.path.dirname(os.path.abspath(__file__))
MD   = os.path.join(HERE, "CLASS12_PHYSICS_INVESTIGATORY_PROJECT_SELF_DESIGNED_TRANSFORMER.md")
HTML = os.path.join(HERE, "project_manuscript.html")
PDF  = os.path.join(HERE, "Class12_Physics_Investigatory_Project_Self_Designed_Transformer.pdf")

CSS = """
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
body { font-family: Helvetica; font-size: 9.8pt; line-height: 1.5; color: #111; }
h1 { font-size: 17pt; text-align: center; margin: 4pt 0 2pt 0; }
h2 { font-size: 13pt; color: #123a73; border-bottom: 1.4pt solid #1f4e9c;
     padding-bottom: 2pt; margin-top: 14pt; margin-bottom: 6pt; }
h3 { font-size: 11pt; color: #123a73; margin-top: 10pt; margin-bottom: 4pt; }
p { margin: 4pt 0; }
ul, ol { margin: 4pt 0 4pt 14pt; padding-left: 10pt; }
li { margin: 2pt 0; }
table { width: 100%; margin: 6pt 0 10pt 0; font-size: 9pt; }
th, td { border: 0.7pt solid #555; padding: 3.5pt 5pt; text-align: left; }
th { background-color: #eef2f9; font-weight: bold; }
pre { background-color: #f7f7f7; border: 0.7pt solid #ddd; border-left: 2.5pt solid #1f4e9c;
      padding: 5pt 7pt; font-family: Courier; font-size: 7.2pt; line-height: 1.25; }
code { font-family: Courier; font-size: 8.6pt; }
blockquote { border-left: 2.5pt solid #b03a2e; margin: 5pt 0 5pt 0; padding: 3pt 8pt;
             background-color: #fdf6f5; color: #222; }
hr { border: none; border-top: 0.6pt solid #bbb; margin: 10pt 0; }
.page { page-break-before: always; }
.pagefirst { page-break-before: avoid; }
.fig { text-align: center; margin: 8pt 0; }
.fig img { width: 90%; border: 0.5pt solid #ddd; }
.figcap { font-size: 8.8pt; font-style: italic; color: #444; text-align: center; }
"""

def build():
    src = open(MD, encoding="utf-8").read()
    html_body = markdown.markdown(src, extensions=["tables", "fenced_code"])

    # Make "<sub>s</sub>" etc. work inside markdown paragraphs (they are inline HTML,
    # python-markdown keeps them but escapes nothing) - nothing to do here.

    # Copy the diagram PNGs next to the HTML so xhtml2pdf finds them via relative path
    gen = os.path.join(HERE, "gen")
    os.makedirs(gen, exist_ok=True)
    for name in ("fig1_transformer_circuit.png", "fig2_relation_graphs.png", "fig3_flowchart_conclusion.png"):
        shutil.copy(os.path.join(HERE, "diagrams", name), os.path.join(gen, name))

    html_body = html_body.replace(
        "<h2>PAGE 5 — CIRCUIT DIAGRAM</h2>",
        '<h2>PAGE 5 — CIRCUIT DIAGRAM</h2>\n'
        '<div class="fig"><img src="gen/fig1_transformer_circuit.png" width="620"/></div>'
        '<p class="figcap">Fig. 1 — Circuit diagram of the self-designed transformer</p>')
    html_body = html_body.replace(
        "<h2>PAGE 10 — FLOWCHART CONCLUSION</h2>",
        '<h2>PAGE 10 — FLOWCHART CONCLUSION</h2>\n'
        '<div class="fig"><img src="gen/fig3_flowchart_conclusion.png" width="560"/></div>'
        '<p class="figcap">Fig. 3 — Flowchart conclusion</p>')
    html_body = html_body.replace(
        "<h2>PAGE 8 — GRAPHS</h2>",
        '<h2>PAGE 8 — GRAPHS</h2>\n'
        '<div class="fig"><img src="gen/fig2_relation_graphs.png" width="660"/></div>'
        '<p class="figcap">Fig. 2 — (i) Vs vs Vp and (ii) (Vs/Vp) vs (Ns/Np)</p>')

    # Start every "PAGE N" section on a fresh PDF page
    parts = re.split(r'(?=<h2>PAGE\s)', html_body)
    wrapped = []
    for i, part in enumerate(parts):
        cls = "pagefirst" if i == 0 else "page"
        wrapped.append(f'<div class="{cls}">{part}</div>')
    body = "\n".join(wrapped)

    doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
           "<title>Class XII Physics Investigatory Project — Self-Designed Transformer</title>"
           f"<style>{CSS}</style></head><body>{body}</body></html>")
    open(HTML, "w", encoding="utf-8").write(doc)

    with open(PDF, "wb") as fh:
        status = pisa.CreatePDF(doc, dest=fh, encoding="utf-8", link_callback=lambda uri, rel: os.path.join(HERE, uri))
    if status.err:
        raise SystemExit(f"PDF generation failed: {status.err}")
    print("Wrote", PDF, os.path.getsize(PDF), "bytes")

if __name__ == "__main__":
    build()
