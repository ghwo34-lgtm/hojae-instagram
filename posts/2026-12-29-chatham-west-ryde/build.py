"""Project post (프로젝트): Chatham, West Ryde — a 62-home new building near the station.

Run from the repo root:  python posts/2026-12-29-chatham-west-ryde/build.py
Drawn illustrations only (no renders to hand); the cover says so. No prices on purpose.
Sources, checked 2026-12-29:
- scion.com.au (2026-09-28): 62 homes, 1-3 bed, 4 shops, rooftop terrace, display apartment by appointment.
- apartments.com.au (2026-09-24 article + listing): six levels, station about 300 m, West Ryde Plaza
  opposite, Coles/Woolworths/library/Anzac Park walkable, about 860 sqm communal space.
  Completion: "late 2026" in the article, "Q1 2027" in the listing, so the slide gives the range.
- ryde.nsw.gov.au: Anzac Park playground and BBQs; West Ryde Library, 2 Graf Ave.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 7
PEACH = "#F6D9B8"
LIGHT = "#F6D98A"


def header(d, idx, title, tag="프로젝트 · Chatham"):
    topbar(d, idx, TOTAL)
    f = font("Bold", 28)
    w = d.textlength(tag, font=f) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=TERRA)
    d.text((80 + w / 2, 183), tag, font=f, fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def card(d, top, rows, label=None):
    """rows: (main, sub); sub is drawn smaller under main."""
    hgt = 62 + (66 if label else 0) + sum(80 + (48 if sub else 0) for _, sub in rows)
    d.rounded_rectangle((80, top, W - 80, top + hgt), radius=28, fill=CREAM)
    y = top + 40
    if label:
        d.text((120, y), label, font=font("SemiBold", 30), fill=TERRA)
        y += 66
    for main, sub in rows:
        d.ellipse((122, y + 16, 134, y + 28), fill=TERRA)
        d.text((156, y), main, font=font("SemiBold", 36), fill=INK)
        y += 62
        if sub:
            d.text((156, y - 8), sub, font=font("Regular", 30), fill=MUTED)
            y += 48
        y += 18
    return top + hgt


def callout(d, top, label, text):
    f = font("Medium", 33)
    hgt = 104 + len(wrap(d, text, f, W - 240)) * int(33 * 1.45)
    d.rounded_rectangle((80, top, W - 80, top + hgt), radius=28, fill=TERRA)
    d.text((120, top + 34), label, font=font("Bold", 30), fill=PEACH)
    text_block(d, (120, top + 84), text, f, fill=CREAM, max_w=W - 240)
    return top + hgt


def source_line(d, text):
    d.text((80, H - 150), text, font=font("Regular", 24), fill=MUTED)


def scene(h):
    """Generic six-level building beside a station platform and a train."""
    s = 2
    im = Image.new("RGB", (W * s, h * s), SAND)
    d = ImageDraw.Draw(im)

    def rect(x0, y0, x1, y1, c, r=0):
        d.rounded_rectangle((x0 * s, y0 * s, x1 * s - 1, y1 * s - 1), radius=r * s, fill=c)

    def tree(x, base, r, c=GREEN):
        rect(x - 5, base - r, x + 5, base, "#5B4630")
        d.ellipse(((x - r) * s, (base - r * 2.7) * s, (x + r) * s, (base - r * 0.7) * s), fill=c)

    d.ellipse((800 * s, 150 * s, 920 * s, 270 * s), fill=GOLD)
    base = h - 150
    # background blocks
    for x, w, t in [(0, 110, 230), (640, 130, 190), (760, 150, 280), (930, 150, 210)]:
        rect(x, base - t, x + w, base, "#DFD2BA")
    # building: 5 upper levels + shops
    x0, x1, fl = 130, 610, 74
    top = base - 6 * fl - 10
    for tx in (190, 250, 480, 545):
        tree(tx, top, 17, "#3F5A48")
    rect(300, top - 34, 430, top - 26, "#5B4630")
    rect(308, top - 30, 314, top, "#5B4630")
    rect(416, top - 30, 422, top, "#5B4630")
    rect(x0, top, x1, base, CREAM)
    rect(x0 - 8, top - 6, x1 + 8, top + 8, TERRA)
    for f in range(5):
        y = top + 20 + f * fl
        for i in range(4):
            wx = x0 + 18 + i * 114
            rect(wx, y, wx + 100, y + 50, LIGHT if (f * 3 + i) % 4 in (0, 2) else "#A9B7AC")
            rect(wx + 48, y, wx + 52, y + 50, CREAM)
            rect(wx - 4, y + 32, wx + 104, y + 54, TERRA if (f + i) % 2 else "#8C9A8F")
    for i in range(4):
        wx = x0 + 18 + i * 114
        rect(wx, base - 62, wx + 100, base, GREEN)
        rect(wx + 8, base - 44, wx + 92, base, LIGHT)
        rect(wx - 3, base - 66, wx + 103, base - 48, GOLD)
    for tx, r in [(70, 34), (665, 38), (1035, 34)]:
        tree(tx, base, r)
    # rail + train
    rect(0, base, W, h, "#CDBD9F")
    rect(0, h - 30, W, h - 22, "#5B4630")
    rect(420, h - 122, 1140, h - 34, GREEN, 18)
    rect(420, h - 62, 1140, h - 50, GOLD)
    for i in range(7):
        rect(480 + i * 92, h - 106, 548 + i * 92, h - 72, LIGHT, 6)
    for i in range(9):
        cx = 470 + i * 75
        d.ellipse(((cx - 10) * s, (h - 42) * s, (cx + 10) * s, (h - 22) * s), fill=INK)
    return im.resize((W, h), Image.LANCZOS)


def cover():
    img, d = canvas(TERRA)
    ph = 800
    img.paste(scene(ph), (0, 0))
    topbar(d, 1, TOTAL)
    d.text((80, ph + 60), "화요일 프로젝트 · West Ryde Chatham", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 115), "역 가까운 동네에\n62세대 새 아파트", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 22), "웨스트라이드 Chatham, 동네부터 같이 볼게요.",
               font("Regular", 36), fill=CREAM)
    d.text((80, H - 80), "일러스트이며 실제 건물 모습과 달라요", font=font("Regular", 24), fill=PEACH)
    save(img, OUT, 1)


def glance():
    img, d = canvas(SAND)
    y = header(d, 2, "Chatham은\n어떤 곳이에요?")
    y = text_block(d, (80, y + 20),
                   "West Ryde역 근처 Chatham Road에 짓고 있는 새 아파트예요. "
                   "Off the plan(완공 전에 먼저 계약하는 새집)이지만 완공이 가까운 편이에요.",
                   font("Regular", 36), fill=INK)
    top = y + 35
    cells = [("62세대", "1·2·3베드룸"), ("6개 층", "1층에는 상가 4곳"),
             ("약 860㎡", "정원·루프탑 공용 공간"), ("2026년 말~2027년 초", "완공 예상 시기")]
    cw, ch, g = 450, 210, 20
    for i, (a, b) in enumerate(cells):
        x, yy = 80 + (i % 2) * (cw + g), top + (i // 2) * (ch + g)
        hot = i == 3
        d.rounded_rectangle((x, yy, x + cw, yy + ch), radius=28, fill=TERRA if hot else CREAM)
        d.text((x + 36, yy + 48 + (8 if hot else 0)), a, font=font("Bold", 39 if hot else 52),
               fill=CREAM if hot else TERRA)
        d.text((x + 36, yy + 128), b, font=font("Medium", 32), fill=PEACH if hot else INK)
    source_line(d, "출처: Scion · apartments.com.au (2026년 9~12월) · 일정은 바뀔 수 있어요")
    footer(d)
    save(img, OUT, 2)


def walk():
    img, d = canvas(SAND)
    y = header(d, 3, "차 없이도\n일상이 이어져요")
    y = card(d, y + 30, [("West Ryde역", "약 300m, T9 노선"),
                         ("West Ryde Plaza", "단지 맞은편, Coles와 Woolworths도 걸어서"),
                         ("West Ryde 도서관", "화·목요일은 저녁 8시까지"),
                         ("Anzac Park", "놀이터와 바비큐 시설이 있는 공원")],
             label="걸어서 갈 수 있는 곳")
    source_line(d, "출처: apartments.com.au · City of Ryde (2026년 12월 확인)")
    footer(d)
    save(img, OUT, 3)


def train():
    img, d = canvas(SAND)
    y = header(d, 4, "T9 한 노선으로\n이어지는 동네들")
    y = text_block(d, (80, y + 20), "한인분들께 익숙한 동네가 같은 노선에 있어요.",
                   font("Regular", 36), fill=INK)
    top, bottom = y + 30, H - 175
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    stops = [("Epping", "메트로 환승"), ("Eastwood", "한인 상권"), ("Denistone", ""),
             ("West Ryde", "Chatham"), ("Meadowbank", ""), ("Rhodes", "쇼핑센터"),
             ("Concord West", ""), ("North Strathfield", "메트로 웨스트 공사 중"),
             ("Strathfield", "여러 노선 환승")]
    gap = (bottom - top - 110) / (len(stops) - 1)
    x = 160
    d.line((x, top + 55, x, bottom - 55), fill=TERRA, width=10)
    for i, (n, note) in enumerate(stops):
        cy = top + 55 + gap * i
        here = n == "West Ryde"
        if here:
            d.rounded_rectangle((110, cy - 36, W - 110, cy + 36), radius=36, fill=TERRA)
        r = 15 if here else 13
        d.ellipse((x - r, cy - r, x + r, cy + r), fill=CREAM, outline=GOLD if here else TERRA, width=6)
        d.text((210, cy), n, font=font("Bold" if here else "SemiBold", 38 if here else 35),
               fill=CREAM if here else INK, anchor="lm")
        if note:
            d.text((W - 150, cy), note, font=font("SemiBold" if here else "Regular", 30),
                   fill=PEACH if here else MUTED, anchor="rm")
    source_line(d, "역 순서만 표시했어요. 시간대에 따라 일부 역은 서지 않을 수 있어요.")
    footer(d)
    save(img, OUT, 4)


def small():
    img, d = canvas(SAND)
    y = header(d, 5, "62세대,\n아담한 단지의 매력")
    y = card(d, y + 30, [("이웃과 얼굴 익히기 좋은 규모", "같은 건물을 쓰는 집이 많지 않아요"),
                         ("공용 공간은 필요한 만큼", "정원, 루프탑 테라스, 바비큐"),
                         ("1층 상가가 생활 가까이", "상가 4곳이 들어올 예정이에요")],
             label="Chatham이라면")
    callout(d, y + 25, "이렇게 골라보세요",
            "수영장이나 짐을 자주 쓰신다면 큰 단지, 조용하고 단순한 생활이 좋다면 "
            "아담한 단지가 잘 맞을 수 있어요.")
    footer(d)
    save(img, OUT, 5)


def display():
    img, d = canvas(SAND)
    y = header(d, 6, "완공 전이라도\n직접 보고 고를 수 있어요")
    y = text_block(d, (80, y + 20),
                   "Chatham은 현장에 디스플레이 아파트(견본 세대)가 있어서 예약하고 둘러볼 수 있어요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 28, [("마감재를 손으로 만져보기", "주방 상판, 수납장, 욕실 타일"),
                         ("방 크기를 몸으로 느껴보기", "침대와 소파 자리는 줄자로"),
                         ("내가 고른 집과 다른 점 묻기", "층, 방향, 평면, 옵션 포함 여부")],
             label="가서 볼 것 3가지")
    source_line(d, "출처: Scion (2026년 9월) · 방문은 예약제")
    footer(d)
    save(img, OUT, 6)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "웨스트라이드,\n같이 걸어보실래요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "Chatham의 평면과 남은 세대가 궁금하시면\n편하게 DM 주세요.",
               font("Regular", 38), fill=SAND)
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


if __name__ == "__main__":
    for make in (cover, glance, walk, train, small, display, cta):
        make()
