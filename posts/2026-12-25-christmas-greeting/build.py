"""Christmas Day greeting (사람/일상): a tree built from little lit houses.

Run from the repo root:  python posts/2026-12-25-christmas-greeting/build.py
All artwork is drawn with Pillow at 2x and scaled down for smooth edges.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, SAND, TERRA, H, W,  # noqa: E402
                      font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 4
S = 2
PINE = "#2F5140"
LIGHT = "#F3CF7A"


def scene(bg, draw_fn, glow=()):
    """Run draw_fn on a 2x canvas; glow is a list of (x, y, radius) soft lights."""
    img = Image.new("RGB", (W, H), bg)
    if glow:
        mask = Image.new("L", (W // 4, H // 4), 0)
        md = ImageDraw.Draw(mask)
        for x, y, r in glow:
            md.ellipse([(x - r) / 4, (y - r) / 4, (x + r) / 4, (y + r) / 4], fill=80)
        mask = mask.filter(ImageFilter.GaussianBlur(32)).resize((W, H))
        img.paste(Image.new("RGB", (W, H), GOLD), (0, 0), mask)
    big = img.resize((W * S, H * S))
    draw_fn(Pen(ImageDraw.Draw(big)))
    img = big.resize((W, H), Image.LANCZOS)
    return img, ImageDraw.Draw(img)


class Pen:
    """ImageDraw wrapper that takes 1080x1350 coordinates."""

    def __init__(self, d):
        self.d = d

    def rect(self, x0, y0, x1, y1, fill, r=0):
        self.d.rounded_rectangle([v * S for v in (x0, y0, x1, y1)], radius=r * S, fill=fill)

    def oval(self, x, y, rx, fill, ry=None):
        ry = ry or rx
        self.d.ellipse([v * S for v in (x - rx, y - ry, x + rx, y + ry)], fill=fill)

    def poly(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)

    def line(self, pts, fill, w):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(w * S), joint="curve")

    def star(self, x, y, r, fill):
        self.poly([(x + math.sin(k * math.pi / 5) * (r if k % 2 == 0 else r * .45),
                    y - math.cos(k * math.pi / 5) * (r if k % 2 == 0 else r * .45))
                   for k in range(10)], fill)

    def house(self, x, base, w, h, wall, roof, windows=2):
        """House with its left edge at x, standing on base."""
        rh = w * .42
        self.rect(x + w * .72, base - h - rh * .85, x + w * .84, base - h, roof)
        self.rect(x, base - h, x + w, base, wall)
        self.poly([(x - w * .08, base - h), (x + w / 2, base - h - rh), (x + w * 1.08, base - h)], roof)
        if windows == 1:
            ws, cx, cy = w * .34, x + w / 2, base - h * .5
            self.window(cx - ws / 2, cy - ws / 2, ws, wall)
        else:
            ws = w * .24
            self.window(x + w * .14, base - h * .72, ws, wall)
            self.window(x + w * .62, base - h * .72, ws, wall)
            self.rect(x + w * .41, base - h * .46, x + w * .59, base, roof, r=2)

    def window(self, x, y, s, bar):
        self.rect(x, y, x + s, y + s, LIGHT, r=2)
        t = max(1.5, s * .08)
        self.rect(x + s / 2 - t / 2, y, x + s / 2 + t / 2, y + s, bar)
        self.rect(x, y + s / 2 - t / 2, x + s, y + s / 2 + t / 2, bar)

    def garland(self, x0, x1, y, sag, n, colors=(LIGHT, TERRA, CREAM)):
        pts = [(x0 + (x1 - x0) * t / 60, y + sag * 4 * (t / 60) * (1 - t / 60)) for t in range(61)]
        self.line(pts, PINE, 4)
        for i in range(n):
            t = (i + .5) / n
            bx, by = x0 + (x1 - x0) * t, y + sag * 4 * t * (1 - t)
            self.rect(bx - 5, by, bx + 5, by + 12, PINE)
            self.oval(bx, by + 24, 11, colors[i % len(colors)], 14)


def night_sky(p, seed, y_min, y_max, count):
    rnd = random.Random(seed)
    for _ in range(count):
        p.oval(rnd.uniform(40, W - 40), rnd.uniform(y_min, y_max), rnd.choice((1.5, 2, 3)), "#8C8A6B")


def cover():
    walls = [CREAM, TERRA, SAND, GOLD]
    roofs = {CREAM: TERRA, TERRA: "#8E4529", SAND: PINE, GOLD: "#8A6D31"}

    def art(p):
        night_sky(p, 7, 380, 1150, 60)
        cx, w, gap, row_h = W / 2, 112, 14, 137
        base = 590
        p.star(cx, base - 152, 44, LIGHT)
        k = 0
        for row in range(1, 6):
            x = cx - (row * w + (row - 1) * gap) / 2
            for c in range(row):
                wall = walls[(k + row) % 4]
                p.house(x + c * (w + gap), base, w, 84, wall, roofs[wall], windows=1 if row < 5 else 2)
                k += 1
            base += row_h
        foot = base - row_h
        p.rect(cx - 34, foot, cx + 34, foot + 62, "#6E4A33")
        p.rect(140, foot + 62, W - 140, foot + 66, PINE)

    img, d = scene(GREEN, art, glow=[(W / 2, 480, 150), (W / 2, 900, 330)])
    topbar(d, 1, TOTAL, dark=True)
    d.text((W / 2, 170), "Merry Christmas", font=font("SemiBold", 38), fill=GOLD, anchor="ma")
    d.text((W / 2, 230), "메리 크리스마스", font=font("Bold", 104), fill=SAND, anchor="ma")
    footer(d, dark=True)
    save(img, OUT, 1)


def summer():
    def art(p):
        p.oval(800, 760, 130, GOLD)
        p.rect(0, 860, W, 1070, "#7FA093")
        for x, y, w in ((90, 895, 150), (420, 925, 190), (700, 890, 120), (880, 950, 140), (200, 965, 110)):
            p.rect(x, y, x + w, y + 6, "#A9C0B4", r=3)
        p.oval(W / 2, 1290, 900, "#E3CFA8", 310)
        # Christmas tree on the sand
        cx = 330
        p.rect(cx - 16, 1080, cx + 16, 1140, "#6E4A33")
        for top, half, h in ((710, 90, 150), (800, 130, 170), (905, 172, 190)):
            p.poly([(cx, top), (cx - half, top + h), (cx + half, top + h)], PINE)
        p.star(cx, 706, 34, GOLD)
        for x, y, c in ((305, 820, TERRA), (355, 850, LIGHT), (270, 925, LIGHT), (330, 940, CREAM),
                        (395, 930, TERRA), (225, 1060, TERRA), (290, 1045, LIGHT), (365, 1060, TERRA),
                        (430, 1050, CREAM)):
            p.oval(x, y, 12, c)
        # beach umbrella and presents
        p.line([(762, 860), (762, 1130)], CREAM, 10)
        px, py = 762, 900
        for i, rx in enumerate((190, 118, 44)):
            p.poly([(px + rx * math.cos(math.pi * (1 + t / 40)), py + 140 * math.sin(math.pi * (1 + t / 40)))
                    for t in range(41)], TERRA if i % 2 == 0 else CREAM)
        p.oval(px, py - 143, 8, CREAM)
        for x, w, h, c, rib in ((500, 110, 84, TERRA, CREAM), (585, 78, 56, GREEN, GOLD)):
            p.rect(x, 1140 - h, x + w, 1140, c, r=5)
            p.rect(x + w / 2 - 7, 1140 - h, x + w / 2 + 7, 1140, rib)
            p.oval(x + w / 2 - 14, 1132 - h, 15, rib, 9)
            p.oval(x + w / 2 + 14, 1132 - h, 15, rib, 9)

    img, d = scene(SAND, art)
    topbar(d, 2, TOTAL)
    y = text_block(d, (80, 180), "눈 대신 햇살,\n시드니의 크리스마스", font("Bold", 76), fill=GREEN, spacing=1.3)
    text_block(d, (80, y + 26), "한여름에 맞는 크리스마스,\n올해는 누구와 보내고 계신가요?",
               font("Regular", 40), fill=INK)
    footer(d)
    save(img, OUT, 2)


def home():
    def art(p):
        p.rect(0, 1130, W, H, "#E2D3B7")
        x0, x1, base = 190, 890, 1130
        p.rect(730, 600, 800, 760, "#8E4529")
        p.rect(x0, 780, x1, base, CREAM)
        p.poly([(x0 - 60, 790), (W / 2, 560), (x1 + 60, 790)], TERRA)
        p.garland(x0, x1, 796, 38, 13, (GOLD, TERRA, PINE))
        # big window with a tree inside
        p.rect(245, 880, 575, 1070, GREEN, r=8)
        p.rect(257, 892, 563, 1058, LIGHT, r=4)
        p.rect(402, 1038, 418, 1058, "#6E4A33")
        for top, half, h in ((908, 34, 60), (942, 50, 60), (978, 66, 62)):
            p.poly([(410, top), (410 - half, top + h), (410 + half, top + h)], PINE)
        p.star(410, 908, 14, TERRA)
        for bx, by in ((400, 955), (424, 988), (388, 1000), (440, 1026), (404, 1030)):
            p.oval(bx, by, 5, CREAM)
        # family at the window
        for hx, hy, r, c in ((300, 975, 21, TERRA), (345, 1003, 15, GOLD), (505, 972, 22, GREEN)):
            p.poly([(hx - r * 1.5, 1058), (hx - r * 1.1, hy + r * 1.2), (hx + r * 1.1, hy + r * 1.2),
                    (hx + r * 1.5, 1058)], c)
            p.oval(hx, hy, r, "#5B4636")
        # door with wreath
        p.rect(660, 890, 815, base, GREEN, r=8)
        p.oval(737, 965, 46, "#4F7A62")
        p.oval(737, 965, 25, GREEN)
        for a in range(0, 360, 60):
            p.oval(737 + 35 * math.cos(math.radians(a)), 965 + 35 * math.sin(math.radians(a)), 6, LIGHT)
        p.poly([(737, 1010), (713, 996), (713, 1026)], TERRA)
        p.poly([(737, 1010), (761, 996), (761, 1026)], TERRA)
        p.oval(795, 1040, 7, GOLD)
        for bx in (110, 970):
            p.oval(bx, 1105, 74, PINE, 58)
            for dx, dy in ((-30, -10), (8, -30), (34, 2), (-4, 8)):
                p.oval(bx + dx, 1105 + dy, 7, LIGHT)

    img, d = scene(SAND, art)
    topbar(d, 3, TOTAL)
    y = text_block(d, (80, 180), "불 켜진 창 하나가\n더 반가운 날이에요", font("Bold", 76), fill=GREEN, spacing=1.3)
    text_block(d, (80, y + 26), "어떤 집이든, 함께 웃는 사람이 있다면\n오늘 가장 따뜻한 집이에요.",
               font("Regular", 40), fill=INK)
    footer(d)
    save(img, OUT, 3)


def thanks():
    def art(p):
        p.garland(-30, W / 2, 150, 60, 9)
        p.garland(W / 2, W + 30, 150, 60, 9)

    img, d = scene(GREEN, art, glow=[(W / 2, 190, 300)])
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 350), "함께해 주셔서\n고맙습니다", font("Bold", 88), fill=SAND, spacing=1.3)
    text_block(d, (80, y + 26), "가족과 함께 편안하고 따뜻한 연말 보내세요.\n새해에도 시드니 집 이야기, 쉽게 전해드릴게요.",
               font("Regular", 40), fill=SAND)
    top = H - 470
    d.line((80, top, W - 80, top), fill="#3A4A40", width=2)
    d.text((80, top + 45), "상담 문의", font=font("SemiBold", 34), fill=TERRA)
    yy = top + 110
    for line, col in [("hojae@sweetrealty.com.au", SAND), ("0435 938 771", SAND),
                      ("@hojae_sweetrealty", GOLD)]:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty",
           font=font("Regular", 28), fill="#B9B3A6")
    save(img, OUT, TOTAL)


def preview():
    sheet = Image.new("RGB", (2 * 720 + 30, 2 * 900 + 30), "white")
    for i in range(TOTAL):
        s = Image.open(OUT / f"{i + 1:02d}.png").resize((720, 900))
        sheet.paste(s, (10 + i % 2 * 730, 10 + i // 2 * 910))
    sheet.save(OUT / "preview_all.png")


if __name__ == "__main__":
    for slide in (cover, summer, home, thanks, preview):
        slide()
