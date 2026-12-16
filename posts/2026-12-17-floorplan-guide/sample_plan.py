"""Draws a generic 2-bed sample floor plan (not any real project).

Scale: 100 px = 1 m. Interior 9.4 m x 8.0 m = 75 m2, balcony 6.0 m x 2.0 m = 12 m2.
MARKERS gives the badge positions used on the overview slide.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import GOLD, GREEN, MUTED, font  # noqa: E402

PW, PH = 1800, 1240
BG = "#ECE8DF"
WALL = "#1E1E1E"
FLOOR = "#F8F5EF"
LINE = "#8A8378"
OUT = Path(__file__).resolve().parent / "sample_plan.png"

MARKERS = {1: (470, 520), 2: (470, 715), 3: (1700, 1040), 4: (470, 990), 5: (1350, 1040)}


def draw() -> Image.Image:
    img = Image.new("RGB", (PW, PH), BG)
    d = ImageDraw.Draw(img)

    # ---------- left info panel ----------
    d.line((440, 60, 440, PH - 60), fill=GOLD, width=3)
    d.text((220, 80), "UNIT TYPE", font=font("Medium", 30), fill=GOLD, anchor="ma")
    d.text((220, 125), "B2", font=font("Bold", 150), fill=GOLD, anchor="ma")
    d.text((220, 310), "APARTMENTS", font=font("SemiBold", 28), fill=GOLD, anchor="ma")
    d.text((220, 350), "205, 305", font=font("SemiBold", 30), fill=GOLD, anchor="ma")
    d.line((50, 420, 400, 420), fill=GOLD, width=2)
    d.text((50, 435), "FLOOR PLAN", font=font("SemiBold", 22), fill=MUTED)
    rows = [("Bedrooms", "2"), ("Bathrooms", "2"), ("Car", "1"), ("Aspect", "N"), None,
            ("Total", "87m²"), ("Interior", "75m²"), ("Exterior", "12m²")]
    y = 480
    f = font("Regular", 28)
    for r in rows:
        if r is None:
            y += 20
            continue
        d.text((50, y), r[0], font=f, fill="#4A453E")
        d.text((400, y), r[1], font=font("SemiBold", 28), fill="#4A453E", anchor="ra")
        y += 40
    d.line((50, 830, 400, 830), fill=GOLD, width=2)
    d.text((50, 845), "LEVEL PLAN / 2-3", font=font("SemiBold", 22), fill=MUTED)
    # mini level plan: corridor with 6 units, one highlighted
    lx, ly = 70, 895
    d.rectangle((lx, ly, lx + 310, ly + 190), outline=LINE, width=3)
    d.rectangle((lx, ly + 80, lx + 310, ly + 110), fill="#D9D3C7")
    for i in range(3):
        d.rectangle((lx + i * 103, ly, lx + (i + 1) * 103, ly + 80), outline=LINE, width=2)
        d.rectangle((lx + i * 103, ly + 110, lx + (i + 1) * 103, ly + 190), outline=LINE, width=2)
    d.rectangle((lx + 206 + 2, ly + 112, lx + 309 - 2, ly + 188), fill=GOLD)
    d.text((220, PH - 110), "SAMPLE PLAN", font=font("Bold", 30), fill=GREEN, anchor="ma")
    d.text((220, PH - 70), "For illustration only · Not to scale", font=font("Regular", 20),
           fill=MUTED, anchor="ma")

    # ---------- floor plan ----------
    X0, Y0 = 560, 100            # unit top-left
    X1, Y1 = 1500, 900           # unit bottom-right
    d.rectangle((X0, Y0, X1, Y1), fill=FLOOR)
    # balcony
    BX0, BY1 = 900, 1100
    for gx in range(BX0, X1, 60):
        d.line((gx, Y1, gx, BY1), fill="#D6D0C4", width=2)
    for gy in range(Y1, BY1, 60):
        d.line((BX0, gy, X1, gy), fill="#D6D0C4", width=2)
    d.rectangle((BX0, Y1, X1, BY1), outline=WALL, width=6)

    def wall(x0, y0, x1, y1, w=6):
        d.rectangle((x0, y0, x1, y1) if w == 0 else (x0 - w // 2, y0 - w // 2, x1 + w // 2, y1 + w // 2),
                    fill=WALL)

    # inner walls
    wall(900, Y0, 900, 380)      # bed1 / kitchen
    wall(900, 450, 900, 600)     # bath / living
    wall(900, 690, 900, Y1)      # bed2 / living
    wall(X0, 440, 900, 440)      # bed1 / ensuite+bath
    wall(760, 440, 760, 600)     # ensuite / bath
    wall(X0, 600, 900, 600)      # wet / bed2
    # outer walls (thick)
    d.rectangle((X0 - 10, Y0 - 10, X1 + 10, Y1 + 10), outline=WALL, width=20)

    def gap(x0, y0, x1, y1, fill=FLOOR):
        d.rectangle((x0, y0, x1, y1), fill=fill)

    def window(x0, y0, x1, y1):
        gap(x0, y0, x1, y1, fill="#FFFFFF")
        if x1 - x0 > y1 - y0:
            ym = (y0 + y1) // 2
            d.line((x0, ym, x1, ym), fill=LINE, width=2)
            d.rectangle((x0, y0, x1, y1), outline=WALL, width=2)
        else:
            xm = (x0 + x1) // 2
            d.line((xm, y0, xm, y1), fill=LINE, width=2)
            d.rectangle((x0, y0, x1, y1), outline=WALL, width=2)

    def door(hx, hy, r, start, end, gap_box):
        gap(*gap_box)
        d.arc((hx - r, hy - r, hx + r, hy + r), start, end, fill=LINE, width=2)

    # windows
    window(X0 - 10, 170, X0 + 10, 370)      # bed1 west
    window(620, Y0 - 10, 840, Y0 + 10)      # bed1 north (top)
    window(X0 - 10, 660, X0 + 10, 860)      # bed2 west
    # doors
    door(900, 440, 70, 270, 360, (896, 380, 904, 440))     # bed1
    door(900, 600, 70, 270, 360, (896, 530, 904, 600))     # bath
    door(900, 620, 70, 0, 90, (896, 620, 904, 690))        # bed2
    door(600, 440, 60, 0, 90, (600, 436, 660, 444))        # ensuite from bed1
    door(930, Y0, 80, 0, 90, (930, Y0 - 12, 1010, Y0 + 12))  # entry
    d.text((970, Y0 - 50), "ENTRY", font=font("SemiBold", 22), fill=MUTED, anchor="ma")
    # balcony sliding door
    gap(1000, Y1 - 12, 1400, Y1 + 12, fill="#FFFFFF")
    d.line((1000, Y1 - 4, 1210, Y1 - 4), fill=WALL, width=3)
    d.line((1190, Y1 + 4, 1400, Y1 + 4), fill=WALL, width=3)

    # built-in robes (hatched)
    for bx0, by0, bx1, by1 in [(840, 150, 895, 370), (840, 700, 895, 880)]:
        d.rectangle((bx0, by0, bx1, by1), outline=LINE, width=2)
        for k in range(by0, by1, 22):
            d.line((bx0, k, bx1, min(k + 22, by1)), fill=LINE, width=1)
    # beds
    for bx, by in [(620, 200), (620, 690)]:
        d.rectangle((bx, by, bx + 160, by + 200), outline=LINE, width=2)
        d.rectangle((bx + 15, by + 12, bx + 70, by + 45), outline=LINE, width=2)
        d.rectangle((bx + 90, by + 12, bx + 145, by + 45), outline=LINE, width=2)
    # wet areas
    d.rectangle((575, 455, 650, 585), outline=LINE, width=2)       # ensuite shower
    d.ellipse((690, 545, 740, 590), outline=LINE, width=2)        # toilet
    d.rectangle((775, 455, 885, 505), outline=LINE, width=2)       # bath shower
    d.ellipse((838, 552, 878, 592), outline=LINE, width=2)
    # kitchen
    d.rectangle((1060, Y0 + 2, X1 - 2, Y0 + 70), outline=LINE, width=2)
    d.rectangle((1060, Y0 + 2, 1140, Y0 + 70), fill="#E3DED4", outline=LINE, width=2)
    d.text((1100, Y0 + 26), "REF", font=font("Medium", 18), fill=MUTED, anchor="ma")
    d.rectangle((1250, Y0 + 15, 1320, Y0 + 55), outline=LINE, width=2)  # sink
    d.rectangle((1150, 220, 1420, 290), outline=LINE, width=2)        # island
    # dining + living furniture
    d.rectangle((1110, 420, 1310, 520), outline=LINE, width=2)
    for cx in (1150, 1270):
        d.rectangle((cx - 20, 395, cx + 20, 415), outline=LINE, width=2)
        d.rectangle((cx - 20, 525, cx + 20, 545), outline=LINE, width=2)
    d.rectangle((1030, 780, 1380, 850), outline=LINE, width=2)         # sofa
    d.rectangle((1130, 680, 1290, 740), outline=LINE, width=2)         # coffee table

    # labels (name + size in m)
    lab = font("Bold", 30)
    sub = font("Regular", 22)
    for x, y, name, size in [(730, 260, "BED 1", "3.4 x 3.4"), (730, 760, "BED 2", "3.4 x 3.0"),
                             (705, 470, "ENS", ""), (815, 518, "BATH", ""),
                             (1290, 300, "KITCHEN", ""), (1200, 590, "LIVING / DINING", "6.0 x 5.2"),
                             (1200, 980, "BALCONY", "6.0 x 2.0")]:
        d.text((x, y), name, font=lab if size else font("Bold", 22), fill=WALL, anchor="ma")
        if size:
            d.text((x, y + 38), size, font=sub, fill=MUTED, anchor="ma")

    # north arrow: points DOWN (balcony side faces north)
    cx, cy, r = 1700, 1150, 45
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WALL, width=3)
    d.polygon([(cx, cy + r - 6), (cx - 16, cy - 20), (cx + 16, cy - 20)], fill=WALL)
    d.text((cx - r - 14, cy), "N", font=font("Bold", 32), fill=WALL, anchor="rm")
    return img


if __name__ == "__main__":
    draw().save(OUT)
