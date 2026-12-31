#!/usr/bin/env python3
"""
Generate a one-page decorative Introduction (Page 1) design that the student
can copy by hand onto a blank ruled punch sheet.

Output: transformer_project/final14/Intro_Page1_Design.pdf
Run:    python3 transformer_project/build_intro_page.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "final14", "Intro_Page1_Design.pdf")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H = A4
INK = HexColor("#1b2a8f")
INK_HEAD = HexColor("#101a6e")
RED = HexColor("#c0392b")
GREY = HexColor("#8a97a5")
RULE = HexColor("#9db8d2")
MARGIN_C = HexColor("#7fa8c9")
CORE_FILL = HexColor("#dfe6ee")

X_LEFT = 84
X_RIGHT = 552
TOP_Y = 698
STEP = 26.0
N_SLOTS = 24

PARA1 = [
    "In daily life, electricity is supplied to our homes at",
    "about 220 V from power stations. But different",
    "appliances need different voltages. A mobile charger",
    "needs 5 V, a bulb may need 12 V and some machines",
    "need 440 V. The voltage of alternating current can",
    "be changed by a device called a transformer.",
]
PARA2 = [
    "A transformer works on mutual induction. A changing",
    "current in the primary coil produces a changing flux",
    "in the laminated soft-iron core. This flux links the",
    "secondary coil and induces e.m.f. in it. The input coil",
    "is the primary coil (Np turns) and the output coil is",
    "the secondary coil (Ns turns). If Ns > Np, voltage is",
    "stepped up. If Ns < Np, it is stepped down.",
]


def baseline(slot):
    return TOP_Y - slot * STEP


def draw_transformer(c, slot_top):
    """Small core-and-coils sketch in the diagram slots (slot_top .. slot_top+3)."""
    top = baseline(slot_top) + 18      # top of core
    bottom = baseline(slot_top + 3) - 2  # bottom of core
    cx = (X_LEFT + X_RIGHT) / 2
    ow, oh = 116, top - bottom
    x0, x1 = cx - ow / 2, cx + ow / 2
    # core (hollow rectangle, thick outline)
    c.setStrokeColor(INK); c.setLineWidth(2.6)
    c.setFillColor(CORE_FILL)
    c.roundRect(x0, bottom, ow, oh, 3, stroke=1, fill=1)
    c.setFillColor(HexColor("#ffffff"))
    c.roundRect(x0 + 20, bottom + 17, ow - 40, oh - 34, 2, stroke=1, fill=1)
    # core lamination lines on top bar
    c.setStrokeColor(INK); c.setLineWidth(0.7)
    for ly in (top - 6, top - 11):
        c.line(x0 + 3, ly, x1 - 3, ly)
    # coils: loops around left and right limbs
    c.setStrokeColor(RED); c.setLineWidth(1.5)
    n = 6
    for i in range(n):
        yy = bottom + 14 + i * ((oh - 28) / (n - 1))
        c.ellipse(x0 - 9, yy - 5, x0 + 23, yy + 5, stroke=1, fill=0)
        c.ellipse(x1 - 23, yy - 5, x1 + 9, yy + 5, stroke=1, fill=0)
    # labels
    mid = (top + bottom) / 2
    c.setFillColor(INK_HEAD); c.setFont("Helvetica-Bold", 10)
    c.drawRightString(x0 - 18, mid + 4, "Primary coil")
    c.setFont("Helvetica", 9.5)
    c.drawRightString(x0 - 18, mid - 9, "(Np turns)")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x1 + 18, mid + 4, "Secondary coil")
    c.setFont("Helvetica", 9.5)
    c.drawString(x1 + 18, mid - 9, "(Ns turns)")
    c.setFont("Helvetica-Bold", 10)
    tw = c.stringWidth("Laminated soft-iron core", "Helvetica-Bold", 10)
    c.drawString(cx - tw / 2, top + 7, "Laminated soft-iron core")


def build():
    c = canvas.Canvas(OUT, pagesize=A4)
    c.setTitle("Introduction Page 1 design - Self-Designed Transformer")

    # guide label (preview only, above the sheet frame - do not copy)
    c.setFillColor(GREY); c.setFont("Helvetica", 8)
    c.drawString(X_LEFT, H - 26, "Intro Page 1 design - copy by hand on your blank sheet")
    c.drawRightString(X_RIGHT, H - 26, "Design preview")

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
        y = baseline(i) - 4
        c.line(72, y, X_RIGHT, y)
    # header double line + Date/Page box (Page = 1)
    c.setStrokeColor(MARGIN_C); c.setLineWidth(0.9)
    c.line(66, 740, X_RIGHT, 740); c.line(66, 736, X_RIGHT, 736)
    c.setStrokeColor(GREY); c.setLineWidth(0.7)
    c.roundRect(438, 750, 114, 34, 3, stroke=1, fill=0)
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5)
    c.drawString(444, 772, "Date"); c.line(472, 770, 546, 770)
    c.drawString(444, 758, "Page"); c.line(472, 756, 546, 756)
    c.setFillColor(INK); c.setFont("Helvetica", 9)
    c.drawRightString(542, 759, "1")

    # decorative double border inside the sheet edges
    bx0, bx1, by0, by1 = 80, 546, 64, 732
    c.setStrokeColor(INK_HEAD); c.setLineWidth(1.6)
    c.rect(bx0, by0, bx1 - bx0, by1 - by0, stroke=1, fill=0)
    c.setLineWidth(0.7)
    c.rect(bx0 + 5, by0 + 5, bx1 - bx0 - 10, by1 - by0 - 10, stroke=1, fill=0)
    # corner circles
    c.setFillColor(RED)
    for (px, py) in [(bx0, by0), (bx1, by0), (bx0, by1), (bx1, by1)]:
        c.circle(px, py, 4.5, stroke=0, fill=1)

    # heading INTRODUCTION (slot 1) in sketch-pen red, double underline
    c.setFillColor(RED); c.setFont("Helvetica-Bold", 21)
    title = "INTRODUCTION"
    tw = c.stringWidth(title, "Helvetica-Bold", 21)
    tx = (X_LEFT + X_RIGHT) / 2 - tw / 2
    ty = baseline(1)
    c.drawString(tx, ty, title)
    c.setStrokeColor(RED); c.setLineWidth(1.4)
    c.line(tx, ty - 6, tx + tw, ty - 6)
    c.setLineWidth(0.8)
    c.line(tx + 6, ty - 11, tx + tw - 6, ty - 11)

    # paragraph 1 (slots 3-8)
    c.setFillColor(INK); c.setFont("Helvetica", 12.5)
    for i, line in enumerate(PARA1):
        c.drawString(X_LEFT, baseline(3 + i), line)

    # diagram (slots 10-13) + caption (slot 14)
    draw_transformer(c, 10)
    c.setFillColor(INK); c.setFont("Helvetica-Oblique", 10.5)
    cap = "Fig. - Self-designed transformer (core and coils)"
    tw = c.stringWidth(cap, "Helvetica-Oblique", 10.5)
    c.drawString((X_LEFT + X_RIGHT) / 2 - tw / 2, baseline(14), cap)

    # paragraph 2 (slots 15-21)
    c.setFillColor(INK); c.setFont("Helvetica", 12.5)
    for i, line in enumerate(PARA2):
        c.drawString(X_LEFT, baseline(15 + i), line)

    # bottom line + Regular / Signature (as on the real sheet)
    c.setStrokeColor(MARGIN_C); c.setLineWidth(0.9)
    c.line(66, 58, X_RIGHT, 58); c.line(66, 54, X_RIGHT, 54)
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5)
    c.drawString(76, 42, "Regular")
    c.drawRightString(X_RIGHT, 42, "Signature ........................")

    c.showPage()
    c.save()
    print("Wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
