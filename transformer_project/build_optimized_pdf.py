#!/usr/bin/env python3
"""
Build the OPTIMIZED project files, sized to the student's actual handwriting
(measured from their written Page 1 photo: ~20 ruled lines per side,
~55 characters per line, max 21 written lines per side).

Outputs (inside transformer_project/optimized/):
  Optimized_HANDWRITE_SIDES.pdf  -> 10 ruled-side pages, drawn like the real
                                    punch sheet (ruled lines, margin, holes),
                                    each page pre-broken into the exact lines
                                    to write.
  Optimized_PRINT_PAGES.pdf      -> 7 pages to print & paste on blank sides
                                    (regenerated via build_short_pdf.py).
  OPTIMIZED_FOR_MY_WRITING.md    -> same content as text + sheet map.

Run:  python3 transformer_project/build_optimized_pdf.py
"""
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
OPT = os.path.join(HERE, "optimized")
os.makedirs(OPT, exist_ok=True)

# ----------------------------------------------------------------------------- content
# Slot types: ('h', text) heading, ('s', text) sub-heading, ('b', text) body,
#             ('c', text) centred formula, ('-', '') blank line,
#             ('table', header, rows, aligns)  occupies 1+len(rows) slots
# aligns: list of 'l'/'c' per column
INDEX_TABLE = (
    ["S.No.", "Topic", "Page No.", "Teacher's Sign."],
    [["1.", "Introduction", "1", ""],
     ["2.", "Aim and Apparatus Required", "2", ""],
     ["3.", "Theory", "3", ""],
     ["4.", "Practical Analysis", "4", ""],
     ["5.", "Procedure", "5", ""],
     ["6.", "Observations", "6", ""],
     ["7.", "Calculations and Graphs", "7", ""],
     ["8.", "Result, Inference and Conclusion", "8", ""],
     ["9.", "Precautions, Sources of Error", "9", ""],
     ["", "and Bibliography", "", ""]],
    ["c", "l", "c", "l"],
    [84, 150, 392, 462, 552],
)
TABLE1 = (
    ["S.No.", "Input Vp (V)", "Output Vs (V)", "Vs/Vp"],
    [["1", "2.0", "0.90", "0.45"],
     ["2", "4.0", "1.80", "0.45"],
     ["3", "6.0", "2.70", "0.45"],
     ["4", "8.0", "3.60", "0.45"],
     ["5", "10.0", "4.50", "0.45"],
     ["6", "12.0", "5.40", "0.45"]],
    ["c", "c", "c", "c"],
    [84, 190, 300, 430, 552],
)
TABLE2 = (
    ["S.No.", "Ns (turns)", "Ns/Np", "Vs (V)", "Vs/Vp"],
    [["1", "300", "0.50", "2.70", "0.45"],
     ["2", "600", "1.00", "5.42", "0.90"],
     ["3", "900", "1.50", "8.12", "1.35"],
     ["4", "1200", "2.00", "10.84", "1.81"],
     ["5", "1500", "2.50", "13.55", "2.26"],
     ["6", "1800", "3.00", "16.22", "2.70"]],
    ["c", "c", "c", "c", "c"],
    [84, 168, 284, 374, 464, 552],
)

# Page 1 = EXACTLY what the student has already written (no rewrite).
PAGE1_DONE = [
    ("b", "In our daily life, electricity is supplied to homes at a"),
    ("b", "very high alternating voltage (about 220V in India)"),
    ("b", "from power stations. However, different electrical"),
    ("b", "appliances need different voltages to work - a mobile"),
    ("b", "charger may need 5V, a bulb may need 12V, and"),
    ("b", "industrial machines may need 440V. The device that"),
    ("b", "changes the voltage of an alternating current is called"),
    ("b", "transformer."),
    ("-", ""),
    ("b", "A transformer works on the principle of mutual"),
    ("b", "induction - when the current in one coil changes, it"),
    ("b", "produces a changing magnetic flux which induces an"),
    ("b", "electromotive force (e.m.f.) in a nearby coil."),
    ("b", "A transformer consists of two insulated copper coils"),
    ("b", "wound on a common laminated soft-iron core :"),
    ("b", "- The coil connected to the input supply is called"),
    ("b", "the primary coil (Np turns)."),
    ("b", "- The coil connected to the output (load) is called"),
    ("b", "the secondary coil (Ns turns)."),
    ("b", "Depending on the number of turns, a transformer may"),
    ("b", "step up the voltage (Ns > Np) or step down the"),
    ("b", "voltage (Ns < Np)."),
]

PAGES = [
    dict(sheet=1, page_label="", label="Sheet 1 - ruled side : INDEX",
         slots=[("h", "INDEX"), ("-", ""),
                ("table",) + INDEX_TABLE]),
    dict(sheet=2, page_label="1", label="Sheet 2 - ruled side : Page 1 INTRODUCTION (already written by you)",
         heading_above="INTRODUCTION",
         note=["ALREADY WRITTEN BY YOU - DO NOT REWRITE THIS PAGE.",
               "Only add the heading INTRODUCTION in the top blank lines (see README correction)."],
         slots=PAGE1_DONE),
    dict(sheet=3, page_label="2", label="Sheet 3 - ruled side : Page 2 AIM AND APPARATUS",
         slots=[
             ("h", "AIM AND APPARATUS"),
             ("s", "AIM :"),
             ("b", "To investigate the relation between the ratio of"),
             ("b", "(i) output and input voltage and (ii) number of turns"),
             ("b", "in the secondary coil and primary coil of a"),
             ("b", "self-designed transformer."),
             ("-", ""),
             ("s", "APPARATUS REQUIRED :"),
             ("b", "1. Laminated soft-iron core (C-core)"),
             ("b", "2. Insulated copper wire (28-30 gauge)"),
             ("b", "3. A.C. variac source (0-15 V)"),
             ("b", "4. Two A.C. voltmeters (0-20 V)"),
             ("b", "5. A.C. ammeter (0-5 A)"),
             ("b", "6. Bulb as load and connecting wires"),
             ("b", "7. Sandpaper, insulating tape, metre scale"),
             ("-", ""),
             ("b", "Note : Np = 600 turns is fixed in this project."),
             ("b", "Ns is changed step by step in Part B."),
         ]),
    dict(sheet=4, page_label="3", label="Sheet 4 - ruled side : Page 3 THEORY",
         slots=[
             ("h", "THEORY"),
             ("b", "When an alternating voltage is applied to the"),
             ("b", "primary coil, alternating current flows in it."),
             ("b", "It produces a changing magnetic flux in the"),
             ("b", "laminated soft-iron core."),
             ("b", "This flux links the secondary coil and induces"),
             ("b", "an e.m.f. in it by mutual induction."),
             ("b", "By Faraday's law, the flux linked with each"),
             ("b", "turn is same for both coils, so -"),
             ("c", "es/ep = Ns/Np = K"),
             ("b", "Here, K is called the transformation ratio."),
             ("b", "For an ideal transformer, terminal voltages"),
             ("b", "are equal to the induced e.m.f.s, so -"),
             ("c", "Vs/Vp = Ns/Np = K"),
             ("b", "Due to losses, actual Vs/Vp is slightly less"),
             ("b", "than Ns/Np."),
             ("s", "Losses are :"),
             ("b", "1. Flux leakage    2. Copper loss (I2R heating)"),
             ("b", "3. Eddy current loss   4. Hysteresis loss"),
             ("b", "Laminated core reduces eddy current loss and"),
             ("b", "soft iron reduces hysteresis loss."),
         ]),
    dict(sheet=5, page_label="4", label="Sheet 5 - ruled side : Page 4 PRACTICAL ANALYSIS",
         slots=[
             ("h", "PRACTICAL ANALYSIS"),
             ("s", "OBJECTIVE :"),
             ("b", "To investigate the relation between the ratio of"),
             ("b", "(i) output and input voltage and (ii) number of turns"),
             ("b", "in the secondary coil and primary coil of a"),
             ("b", "self-designed transformer."),
             ("-", ""),
             ("s", "DESIGN OF THE TRANSFORMER :"),
             ("b", "A laminated soft-iron C-core is taken."),
             ("b", "Primary coil is wound on one limb and the"),
             ("b", "secondary coil is wound on the other limb."),
             ("b", "Primary turns are fixed : Np = 600 turns."),
             ("b", "Secondary turns are changed as 300, 600,"),
             ("b", "900, 1200, 1500 and 1800 turns."),
             ("b", "Windings are tight, uniform and insulated"),
             ("b", "from each other and from the core."),
         ]),
    dict(sheet=6, page_label="5", label="Sheet 6 - ruled side : Page 5 PROCEDURE",
         slots=[
             ("h", "PROCEDURE"),
             ("s", "Part A : Vs versus Vp"),
             ("b", "1. Make neat and tight connections as per"),
             ("b", "   circuit diagram."),
             ("b", "2. Take Np = 600 turns and Ns = 300 turns."),
             ("b", "3. Connect the primary to the A.C. source"),
             ("b", "   through the ammeter."),
             ("b", "4. Connect the lamp across the secondary coil."),
             ("b", "   Measure Vp and Vs with voltmeters."),
             ("b", "5. Set Vp = 2, 4, 6, 8, 10 and 12 V, one by"),
             ("b", "   one, and note Vs every time."),
             ("b", "6. Calculate Vs/Vp for each reading."),
             ("-", ""),
             ("s", "Part B : Vs/Vp versus Ns/Np"),
             ("b", "1. Keep Np = 600 turns and Vp = 6.0 V fixed."),
             ("b", "2. Wind secondary with Ns = 300 turns and"),
             ("b", "   measure Vs."),
             ("b", "3. Repeat with Ns = 600, 900, 1200, 1500"),
             ("b", "   and 1800 turns. Measure Vs every time."),
             ("b", "4. Calculate Ns/Np and Vs/Vp for each set."),
             ("b", "5. Plot the two graphs from Tables 1 and 2."),
         ]),
    dict(sheet=7, page_label="6", label="Sheet 7 - ruled side : Page 6 OBSERVATIONS",
         slots=[
             ("h", "OBSERVATIONS"),
             ("s", "Table 1 : Vs versus Vp  (Np = 600, Ns = 300)"),
             ("table",) + TABLE1,
             ("b", "Mean value of Vs/Vp = 0.45  (constant)"),
             ("-", ""),
             ("s", "Table 2 : Vs/Vp versus Ns/Np  (Vp = 6.0 V)"),
             ("table",) + TABLE2,
         ]),
    dict(sheet=8, page_label="7", label="Sheet 8 - ruled side : Page 7 CALCULATIONS AND GRAPHS",
         slots=[
             ("h", "CALCULATIONS"),
             ("s", "From the tables :"),
             ("b", "1. From Table 1, Vs/Vp = 0.45 is constant."),
             ("b", "   So Vs is proportional to Vp."),
             ("b", "2. From Table 2, Vs/Vp = 0.90 x (Ns/Np)."),
             ("b", "3. Slope of Vs/Vp vs Ns/Np graph = 0.90 = K."),
             ("-", ""),
             ("s", "Sample calculation (Table 2, S.No. 1) :"),
             ("b", "Vs/Vp = 2.70/6.0 = 0.45 ; Ns/Np = 300/600 = 0.50"),
             ("b", "K = (Vs/Vp)/(Ns/Np) = 0.45/0.50 = 0.90"),
             ("-", ""),
             ("s", "Sample calculation (Table 2, S.No. 4) :"),
             ("b", "Vs/Vp = 10.84/6.0 = 1.81 ; Ns/Np = 1200/600 = 2.00"),
             ("b", "K = 1.81/2.00 = 0.90  (approx.)"),
             ("-", ""),
             ("b", "So K = 0.90 is constant throughout."),
             ("s", "GRAPHS :"),
             ("b", "Fig. (i) Vs vs Vp : straight line through origin."),
             ("b", "Slope = 0.45.  Fig. (ii) Vs/Vp vs Ns/Np :"),
             ("b", "straight line through origin. Slope = 0.90."),
         ]),
    dict(sheet=9, page_label="8", label="Sheet 9 - ruled side : Page 8 RESULT, INFERENCE AND CONCLUSION",
         slots=[
             ("h", "RESULT AND INFERENCE"),
             ("b", "1. For fixed coils, Vs/Vp remains constant"),
             ("b", "   (0.45) when Vp is varied from 2 V to 12 V."),
             ("b", "2. Vs/Vp is directly proportional to Ns/Np."),
             ("b", "3. Vs vs Vp and Vs/Vp vs Ns/Np graphs are"),
             ("b", "   straight lines passing through the origin."),
             ("c", "Vs/Vp = K x (Ns/Np) ,   K = 0.90"),
             ("-", ""),
             ("s", "INFERENCE :"),
             ("b", "- If Ns > Np, transformer steps up voltage."),
             ("b", "- If Ns < Np, transformer steps down voltage."),
             ("b", "- K < 1 due to flux leakage and losses."),
             ("b", "- Laminated core reduces eddy current loss."),
             ("-", ""),
             ("s", "CONCLUSION :"),
             ("b", "Ratio of output to input voltage is directly"),
             ("b", "proportional to ratio of turns in secondary"),
             ("b", "and primary coils of the transformer."),
         ]),
    dict(sheet=10, page_label="9", label="Sheet 10 - ruled side : Page 9 PRECAUTIONS, SOURCES OF ERROR, BIBLIOGRAPHY",
         slots=[
             ("h", "PRECAUTIONS"),
             ("b", "1. Connections should be neat, clean and tight."),
             ("b", "2. Number of turns should be counted carefully."),
             ("b", "3. Windings should be tight, uniform and insulated."),
             ("b", "4. Use laminated soft-iron core to reduce eddy loss."),
             ("b", "5. Voltmeter in parallel and ammeter in series."),
             ("b", "6. Switch off supply before changing connections."),
             ("-", ""),
             ("s", "SOURCES OF ERROR :"),
             ("b", "1. Flux leakage between primary and secondary."),
             ("b", "2. Resistance of windings causes voltage drop."),
             ("b", "3. Eddy current and hysteresis losses in core."),
             ("b", "4. Error in counting of turns and meter reading."),
             ("-", ""),
             ("s", "BIBLIOGRAPHY :"),
             ("b", "1. NCERT Physics, Class XII, Part I and II."),
             ("b", "2. CBSE Physics Curriculum 2026-27, Page 19."),
             ("b", "3. Comprehensive Practical Physics, Class XII."),
             ("b", "4. H.C. Verma, Concepts of Physics, Vol. 2."),
         ]),
]
# ----------------------------------------------------------------------------- drawing
W, H = A4
INK = HexColor("#1b2a8f")       # dark blue ink, like the student's pen
INK_HEAD = HexColor("#101a6e")
GREY = HexColor("#8a97a5")
RULE = HexColor("#9db8d2")
MARGIN_C = HexColor("#7fa8c9")
RED = HexColor("#b03a2e")
X_LEFT = 84        # left margin (text start)
X_RIGHT = 552
TOP_Y = 698        # baseline of slot 0
STEP = 26.0
N_SLOTS = 24



def slot_count(slots):
    n = 0
    for s in slots:
        n += (1 + len(s[2])) if s[0] == "table" else 1
    return n


def draw_sheet_frame(c, page, page_no_total):
    # top guide label (not part of notebook)
    c.setFillColor(GREY); c.setFont("Helvetica", 8)
    c.drawString(X_LEFT, H - 26, page["label"])
    c.drawRightString(X_RIGHT, H - 26, f"Optimized copy guide  {page_no_total}/10")
    for txt in page.get("note", []):
        c.setFillColor(RED); c.setFont("Helvetica-Bold", 8.5)
        c.drawString(X_LEFT, H - 40, txt) if txt is page["note"][0] else None
    if page.get("note"):
        c.setFillColor(RED); c.setFont("Helvetica", 8.5)
        c.drawString(X_LEFT, H - 54, page["note"][1])

    # punch holes
    for hy in (560, 252):
        c.setStrokeColor(HexColor("#9c8a68")); c.setFillColor(HexColor("#e3d5b8"))
        c.circle(38, hy, 9, stroke=1, fill=1)
    # vertical margin (double line)
    c.setStrokeColor(MARGIN_C); c.setLineWidth(0.9)
    c.line(66, 52, 66, 742); c.line(72, 52, 72, 742)
    # ruled lines
    c.setStrokeColor(RULE); c.setLineWidth(0.6)
    for i in range(N_SLOTS):
        y = TOP_Y - i * STEP - 4
        c.line(72, y, X_RIGHT, y)
    # header double line + Date/Page box
    c.setStrokeColor(MARGIN_C); c.setLineWidth(0.9)
    c.line(66, 740, X_RIGHT, 740); c.line(66, 736, X_RIGHT, 736)
    c.setStrokeColor(GREY); c.setLineWidth(0.7)
    c.roundRect(438, 750, 114, 34, 3, stroke=1, fill=0)
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5)
    c.drawString(444, 772, "Date")
    c.line(472, 770, 546, 770)
    c.drawString(444, 758, "Page")
    c.line(472, 756, 546, 756)
    if page.get("page_label"):
        c.setFillColor(INK); c.setFont("Helvetica", 9)
        c.drawRightString(542, 759, page["page_label"])
    # bottom line + Regular / Signature
    c.setStrokeColor(MARGIN_C)
    c.line(66, 58, X_RIGHT, 58); c.line(66, 54, X_RIGHT, 54)
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5)
    c.drawString(76, 42, "Regular")
    c.drawRightString(X_RIGHT, 42, "Signature ........................")


def draw_centred(c, text, y, font, size, color):
    c.setFont(font, size); c.setFillColor(color)
    tw = c.stringWidth(text, font, size)
    x = (X_LEFT + X_RIGHT) / 2 - tw / 2
    c.drawString(x, y, text)
    return x, tw


def draw_pages(pdf_path):
    c = canvas.Canvas(pdf_path, pagesize=A4)
    c.setTitle("Optimized handwriting sides - Self-Designed Transformer")
    for idx, page in enumerate(PAGES, 1):
        draw_sheet_frame(c, page, idx)
        slot = 0

        def baseline(s):
            return TOP_Y - s * STEP

        if page.get("heading_above"):
            y = baseline(0) + 30
            x, tw = draw_centred(c, page["heading_above"], y, "Helvetica-Bold", 14, INK_HEAD)
            c.setStrokeColor(INK_HEAD); c.setLineWidth(1.0)
            c.line(x, y - 4, x + tw, y - 4)

        for s in page["slots"]:
            kind = s[0]
            y = baseline(slot)
            if kind == "-":
                pass
            elif kind == "h":
                x, tw = draw_centred(c, s[1], y, "Helvetica-Bold", 14.5, INK_HEAD)
                c.setStrokeColor(INK_HEAD); c.setLineWidth(1.0)
                c.line(x, y - 4, x + tw, y - 4)
            elif kind == "s":
                c.setFont("Helvetica-Bold", 12.5); c.setFillColor(INK_HEAD)
                c.drawString(X_LEFT, y, s[1])
            elif kind == "b":
                c.setFont("Helvetica", 12.5); c.setFillColor(INK)
                c.drawString(X_LEFT, y, s[1])
            elif kind == "c":
                draw_centred(c, s[1], y, "Helvetica-Bold", 13, INK)
            elif kind == "table":
                _, header, rows, aligns, bounds = s
                top_y = y + 17
                bottom_y = baseline(slot + len(rows)) - 7
                # verticals + top/bottom borders
                c.setStrokeColor(HexColor("#444444")); c.setLineWidth(0.8)
                for bx in bounds:
                    c.line(bx, bottom_y, bx, top_y)
                c.line(bounds[0], top_y, bounds[-1], top_y)
                c.line(bounds[0], bottom_y, bounds[-1], bottom_y)
                all_rows = [header] + rows
                for r_i, row in enumerate(all_rows):
                    ry = baseline(slot + r_i)
                    bold = (r_i == 0)
                    c.setFont("Helvetica-Bold" if bold else "Helvetica", 11.5)
                    c.setFillColor(INK_HEAD if bold else INK)
                    for ci, val in enumerate(row):
                        x0, x1 = bounds[ci], bounds[ci + 1]
                        if aligns[ci] == "c":
                            tw = c.stringWidth(val, "Helvetica-Bold" if bold else "Helvetica", 11.5)
                            c.drawString((x0 + x1) / 2 - tw / 2, ry, val)
                        else:
                            c.drawString(x0 + 8, ry, val)
                slot += len(rows)  # header slot counted below
            slot += 1
            if slot >= N_SLOTS:
                break
        c.showPage()
    c.save()
    print("Wrote", pdf_path, os.path.getsize(pdf_path), "bytes")


# ----------------------------------------------------------------------------- markdown
def build_markdown(md_path):
    out = []
    out.append("# OPTIMIZED MANUSCRIPT — SIZED TO YOUR HANDWRITING (10 PUNCH SHEETS)\n")
    out.append("Class XII Physics Investigatory Project — Self-Designed Transformer\n")
    out.append("CBSE Physics (042) 2026–27 · Page 19 · Suggested Investigatory Project No. 4\n")
    out.append("> **Measured from your written Page 1 photo:** one ruled side fits about "
               "**20 lines** (your letters are big — about 9–10 words / 55 characters per line). "
               "Every page below is pre-broken into the exact lines to write, **maximum 21 lines "
               "per side**, so nothing overflows. The old short version had up to 337 words on a "
               "page — do not use its handwriting pages any more.\n")
    out.append("## Sheet map — 10 punch sheets (blank side = print & paste, ruled side = write)\n")
    out.append("| Sheet | Blank side (front) — PRINT & PASTE | Ruled side (back) — WRITE BY HAND |")
    out.append("|:---:|---|---|")
    out.append("| 1 | Cover page | Index |")
    out.append("| 2 | *Physics Project* title page | Page 1 — Introduction **(ALREADY WRITTEN)** |")
    out.append("| 3 | Certificate | Page 2 — Aim and Apparatus Required |")
    out.append("| 4 | Acknowledgement | Page 3 — Theory |")
    out.append("| 5 | *(leave blank)* | Page 4 — Practical Analysis |")
    out.append("| 6 | Circuit diagram (Fig. 1) | Page 5 — Procedure |")
    out.append("| 7 | *(leave blank)* | Page 6 — Observations (Tables 1 & 2) |")
    out.append("| 8 | Graphs (Fig. 2) | Page 7 — Calculations and Graphs |")
    out.append("| 9 | *(leave blank)* | Page 8 — Result, Inference and Conclusion |")
    out.append("| 10 | Flowchart conclusion (Fig. 3) | Page 9 — Precautions, Sources of Error, Bibliography |\n")
    out.append("**Print file:** `Optimized_PRINT_PAGES.pdf` (7 pages) — print single-side, paste on the "
               "blank sides of Sheets 1, 2, 3, 4, 6, 8 and 10.\n")
    out.append("> **Page 1 correction (small, 1 minute):** on your written page, 2nd paragraph, "
               "last words of the line *\"...in a nearby coil changes, it\"* and the first words of "
               "the next line *\"produces a\"* are repeated by mistake. Neatly cross out "
               "**changes, it** and **produces a**, put a **full stop (.) after coil**, and write a "
               "small capital **A** just before *transformer*. The sentence then reads correctly: "
               "*\"...induces an e.m.f. in a nearby coil. A transformer consists of two insulated "
               "copper coils...\"* Also add the heading **INTRODUCTION** (underlined) in the blank "
               "lines at the top of your page.\n")

    for page in PAGES:
        out.append(f"## {page['label']}\n")
        if page.get("heading_above"):
            out.append(f"**{page['heading_above']}**  *(write this heading in the top blank lines of your already-written page)*\n")
        for s in page["slots"]:
            if s[0] == "h":
                out.append(f"\n### {s[1]}\n")
            elif s[0] == "s":
                out.append(f"\n**{s[1]}**")
            elif s[0] in ("b", "c"):
                out.append(s[1] + "  ")
            elif s[0] == "table":
                _, header, rows, _, _b = s
                out.append("\n| " + " | ".join(header) + " |")
                out.append("|" + "---|" * len(header))
                for r in rows:
                    out.append("| " + " | ".join(r) + " |")
                out.append("")
        out.append("\n---\n")
    open(md_path, "w", encoding="utf-8").write("\n".join(out))
    print("Wrote", md_path)


# ----------------------------------------------------------------------------- print pages
def build_print_pages():
    sys.path.insert(0, HERE)
    import build_short_pdf as bsp
    bsp.PRINT_PDF = os.path.join(OPT, "Optimized_PRINT_PAGES.pdf")
    bsp.build_print_pages()


if __name__ == "__main__":
    for p in PAGES:
        n = slot_count(p["slots"])
        print(f"Sheet {p['sheet']:2d}: {n} lines  ({p['label']})")
        assert n <= 22, (p["label"], n)
    draw_pages(os.path.join(OPT, "Optimized_HANDWRITE_SIDES.pdf"))
    build_markdown(os.path.join(OPT, "OPTIMIZED_FOR_MY_WRITING.md"))
    build_print_pages()
