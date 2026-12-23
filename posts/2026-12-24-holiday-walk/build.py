"""People/everyday post for Christmas Eve: a 30-minute neighbourhood walk.
Colors: 사람/일상 = gold + warm cream (post-conventions, 2026-12-17).

Run from the repo root:  python posts/2026-12-24-holiday-walk/build.py
Drawn illustrations only (no photos needed). No prices, no project names.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 7
WARM = "#FBF5EA"
GOLD_DEEP = "#8F6E2F"
BROWN = "#2B2112"
LIGHT = "#F6D98A"      # lit windows


def street(img, base):
    """Row of houses with lit windows and a Christmas tree standing on y=base."""
    s = 2
    layer = Image.new("RGBA", (W * s, 420 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    b = 420

    def rect(x0, y0, x1, y1, c):
        d.rectangle((x0 * s, y0 * s, x1 * s - 1, y1 * s - 1), fill=c)

    def poly(pts, c):
        d.polygon([(x * s, y * s) for x, y in pts], fill=c)

    def house(x, w, h, wall, roof):
        top = b - h
        rect(x, top, x + w, b, wall)
        poly([(x - 16, top), (x + w / 2, top - 80), (x + w + 16, top)], roof)
        rect(x + 26, top + 30, x + 74, top + 80, LIGHT)
        rect(x + w - 74, top + 30, x + w - 26, top + 80, LIGHT)
        rect(x + w / 2 - 24, b - 56, x + w / 2 + 24, b, roof)

    def flats(x, w, floors, wall):
        top = b - floors * 62 - 24
        rect(x, top, x + w, b, wall)
        n = 3 if w > 150 else 2
        gap = (w - n * 34) / (n + 1)
        for f in range(floors):
            for i in range(n):
                wx = x + gap + i * (34 + gap)
                lit = (f * 2 + i) % 3 != 1
                rect(wx, top + 24 + f * 62, wx + 34, top + 60 + f * 62,
                     LIGHT if lit else GOLD_DEEP)

    house(70, 200, 150, WARM, TERRA)
    flats(310, 180, 4, BROWN)
    # tree
    cx = 590
    rect(cx - 10, b - 34, cx + 10, b, BROWN)
    for i, (ww, yy) in enumerate([(75, 34), (60, 94), (44, 150)]):
        poly([(cx - ww, b - yy), (cx, b - yy - 100), (cx + ww, b - yy)], GREEN)
    for x, y in [(-34, 52), (6, 66), (38, 48), (-18, 116), (22, 124), (0, 176)]:
        d.ellipse(((cx + x - 7) * s, (b - y - 7) * s, (cx + x + 7) * s, (b - y + 7) * s),
                  fill=LIGHT)
    house(680, 200, 140, SAND, GREEN)
    flats(912, 110, 3, TERRA)
    layer = layer.resize((W, 420), Image.LANCZOS)
    img.paste(layer, (0, base - 420), layer)


def num_badge(d, cx, cy, n, r=29, size=32):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD_DEEP, outline=WARM, width=4)
    d.text((cx, cy + 1), str(n), font=font("Bold", size), fill=WARM, anchor="mm")


def header(d, idx, step, title):
    topbar(d, idx, TOTAL)
    d.rounded_rectangle((80, 170, 290, 228), radius=29, fill=GOLD)
    d.text((185, 183), "사람·일상", font=font("Bold", 28), fill=BROWN, anchor="ma")
    if step:
        num_badge(d, 340, 199, step)
    return text_block(d, (80, 270), title, font("Bold", 62), fill=BROWN, spacing=1.3)


def card(d, top, rows, label):
    """rows: (what to look at, one-line how) stacked for easy reading."""
    h = 104 + len(rows) * 112
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=WARM)
    d.text((120, top + 36), label, font=font("SemiBold", 30), fill=GOLD_DEEP)
    y = top + 92
    for left, right in rows:
        d.ellipse((122, y + 17, 134, y + 29), fill=GOLD_DEEP)
        d.text((156, y), left, font=font("SemiBold", 38), fill=INK)
        d.text((156, y + 54), right, font=font("Regular", 32), fill=MUTED)
        y += 112
    return top + h


def tip(d, top, text):
    f = font("Medium", 34)
    n = len(wrap(d, text, f, W - 240))
    h = 112 + n * int(34 * 1.45)
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=GOLD)
    d.text((120, top + 34), "호재's TIP", font=font("Bold", 28), fill=BROWN)
    text_block(d, (120, top + 82), text, f, fill=BROWN, max_w=W - 240)


def gold_topbar(d, idx):
    f = font("Medium", 26)
    d.text((80, 70), "@hojae_sweetrealty", font=f, fill=BROWN)
    d.text((W - 80, 70), f"{idx:02d} / {TOTAL:02d}", font=f, fill=BROWN, anchor="ra")


def cover():
    img, d = canvas(GOLD)
    gold_topbar(d, 1)
    d.text((80, 210), "크리스마스 연휴, 동네 산책 편", font=font("SemiBold", 34), fill=BROWN)
    y = text_block(d, (80, 275), "이번 연휴엔\n살고 싶은 동네를\n걸어보세요", font("Bold", 96),
                   fill=BROWN, spacing=1.28)
    text_block(d, (80, y + 30), "30분 산책, 이 4가지만 보세요", font("Medium", 42), fill=BROWN)
    d.rectangle((0, 1200, W, H), fill=WARM)
    street(img, 1200)
    footer(d)
    save(img, OUT, 1)


def why():
    img, d = canvas(SAND)
    y = header(d, 2, None, "집 안은 고칠 수 있지만,\n위치는 바꿀 수 없어요")
    text_block(d, (80, y + 24),
               "사진과 평면도로는 동네 분위기를 알기 어려워요. "
               "시간 여유가 있는 연휴에 가볍게 한 바퀴 걸어보세요.",
               font("Regular", 36), fill=INK)
    d.rounded_rectangle((80, 640, W - 80, 1210), radius=28, fill=WARM)
    d.text((120, 676), "오늘의 산책 코스", font=font("SemiBold", 30), fill=GOLD_DEEP)
    stops = [("역까지 걷기", "실제 걸리는 시간"), ("생활 가게", "장보기, 병원, 카페"),
             ("골목 풍경", "소리, 그늘, 공사"), ("저녁에 한 번 더", "밝기, 주차")]
    ys = [778 + i * 118 for i in range(4)]
    for yy in range(ys[0], ys[-1], 20):
        d.ellipse((147, yy - 3, 153, yy + 3), fill=GOLD)
    for i, ((a, b), yy) in enumerate(zip(stops, ys), 1):
        num_badge(d, 150, yy, i)
        d.text((215, yy), a, font=font("SemiBold", 40), fill=INK, anchor="lm")
        d.text((W - 120, yy), b, font=font("Regular", 32), fill=MUTED, anchor="rm")
    footer(d)
    save(img, OUT, 2)


def step(idx, n, title, intro, rows, tip_text):
    img, d = canvas(SAND)
    y = header(d, idx, n, title)
    y = text_block(d, (80, y + 24), intro, font("Regular", 36), fill=INK)
    y = card(d, y + 28, rows, "걸으면서 볼 것")
    tip(d, y + 26, tip_text)
    footer(d)
    save(img, OUT, idx)


def cta():
    img, d = canvas(GOLD)
    gold_topbar(d, TOTAL)
    y = text_block(d, (80, 165), "따뜻한 크리스마스\n보내세요", font("Bold", 84),
                   fill=BROWN, spacing=1.3)
    text_block(d, (80, y + 20),
               "걸어보니 마음에 든 동네가 있다면\nDM으로 동네 이름을 알려주세요.",
               font("Regular", 38), fill=BROWN)
    top = H - 490
    d.rectangle((0, top, W, H), fill=WARM)
    street(img, top)
    d.text((80, top + 65), "상담 문의", font=font("SemiBold", 34), fill=TERRA)
    yy = top + 130
    for line, col in [("hojae@sweetrealty.com.au", BROWN), ("0435 938 771", BROWN),
                      ("@hojae_sweetrealty", GOLD_DEEP)]:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty",
           font=font("Regular", 28), fill=MUTED)
    save(img, OUT, TOTAL)


if __name__ == "__main__":
    cover()
    why()
    step(3, 1, "역이나 정류장까지\n직접 걸어보기",
         "지도에 나온 도보 시간과 실제 느낌은 다를 수 있어요.",
         [("걸리는 시간", "휴대폰 타이머로 직접 재보기"),
          ("언덕과 계단", "유모차나 장바구니가 있다면 어떨지"),
          ("횡단보도와 인도", "큰길을 몇 번 건너야 하는지")],
         "연휴에는 열차와 버스 시간표가 평소와 다를 수 있으니, 배차 간격은 평일에 다시 확인하세요.")
    step(4, 2, "매주 가게 될 곳을\n찾아보기",
         "멋진 맛집보다 자주 갈 곳이 가까운지가 생활을 바꿔요.",
         [("마트와 약국", "걸어서 갈지, 차로 갈지"),
          ("병원(GP)과 어린이집", "GP는 동네 가정의학과 의원이에요"),
          ("공원과 카페", "주말 오전을 보내고 싶은 곳인지")],
         "연휴에는 문 닫은 곳이 많아요. 위치만 봐두고 영업시간은 나중에 확인해도 괜찮아요.")
    step(5, 3, "골목에서\n잠깐 멈춰보기",
         "1분만 가만히 서 있어도 그 동네의 하루가 조금 보여요.",
         [("소리", "큰길, 철길, 비행기 소리"),
          ("그늘과 가로수", "한여름 낮에도 걸을 만한지"),
          ("공사 안내판", "주변에 무엇이 새로 지어지는지")],
         "안내판의 DA는 Development Application, 카운슬에 낸 개발 신청이라는 뜻이에요.")
    step(6, 4, "마음에 들면\n저녁에 한 번 더",
         "같은 길도 해가 진 뒤에는 느낌이 달라요.",
         [("가로등", "역에서 집까지 길이 밝은지"),
          ("길가 주차", "퇴근 후에도 자리가 있는지"),
          ("저녁 소리", "집에서 쉬는 시간에 조용한지")],
         "연휴에는 평소보다 한산할 수 있어요. 평일 출퇴근 시간에도 한 번 더 걸어보세요.")
    cta()
