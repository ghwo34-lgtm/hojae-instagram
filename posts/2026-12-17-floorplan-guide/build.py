"""Information post: how to read an off-the-plan floor plan (self-drawn sample plan, no real project).

Run from the repo root:  python posts/2026-12-17-floorplan-guide/build.py
No prices on purpose; numbers come straight from the developer floor plan.
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))
import sample_plan  # noqa: E402
TOTAL = 8
EXAMPLE = "이해를 돕기 위해 직접 그린 샘플 평면도예요 (실제 프로젝트 아님)"

MARKERS = sample_plan.MARKERS


def num_badge(d, cx, cy, n, r=26, fill=TERRA, size=30):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill, outline=CREAM, width=4)
    d.text((cx, cy + 1), str(n), font=font("Bold", size), fill=CREAM, anchor="mm")


def plan_image(img, d, top, width=W - 160, markers=None, highlight=None):
    src = sample_plan.draw()
    scale = width / src.width
    h = int(src.height * scale)
    pic = src.resize((width, h), Image.LANCZOS)
    x0 = (W - width) // 2
    d.rounded_rectangle((x0 - 12, top - 12, x0 + width + 12, top + h + 12), radius=20, fill=CREAM)
    img.paste(pic, (x0, top))
    for n, (mx, my) in (markers or {}).items():
        cx, cy = x0 + int(mx * scale), top + int(my * scale)
        num_badge(d, cx, cy, n, fill=TERRA if highlight in (None, n) else MUTED)
    d.text((x0, top + h + 26), EXAMPLE, font=font("Regular", 24), fill=MUTED)
    return top + h + 60


def header(d, idx, step, title):
    topbar(d, idx, TOTAL)
    d.rounded_rectangle((80, 170, 250, 228), radius=29, fill=GREEN)
    d.text((165, 183), "정보", font=font("Bold", 28), fill=CREAM, anchor="ma")
    if step:
        num_badge(d, 300, 199, step, r=29, size=32)
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def card(d, top, rows, accent=TERRA, label=None, height=None):
    """rows: list of (left, right) pairs; right may be ''."""
    lh = 66
    h = height or (len(rows) * lh + (110 if label else 70))
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=CREAM)
    y = top + 40
    if label:
        d.text((120, y), label, font=font("SemiBold", 30), fill=accent)
        y += 66
    for left, right in rows:
        d.ellipse((122, y + 14, 134, y + 26), fill=accent)
        d.text((156, y), left, font=font("SemiBold", 36), fill=INK)
        if right:
            d.text((W - 120, y + 2), right, font=font("Regular", 32), fill=MUTED, anchor="ra")
        y += lh
    return top + h


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 400), "집구매 A to Z · 평면도 편", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 460), "분양 평면도,\n어디부터\n봐야 할까요?", font("Bold", 92),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 80), "한 장의 도면에서 꼭 확인할\n5가지를 순서대로 짚어드려요.",
               font("Regular", 40), fill=SAND)
    footer(d, dark=True)
    save(img, OUT, 1)


def overview():
    img, d = canvas(SAND)
    y = header(d, 2, None, "평면도 한 장, 5가지 포인트")
    y = plan_image(img, d, y + 40, width=840, markers=MARKERS)
    items = ["방·욕실·주차", "면적 (Interior / Exterior)", "향 (Aspect)", "건물 속 위치",
             "도면 속 디테일"]
    yy = y + 10
    for i, t in enumerate(items, 1):
        col = 0 if i <= 3 else 1
        row = i - 1 if i <= 3 else i - 4
        x = 80 + col * 470
        num_badge(d, x + 22, yy + row * 58 + 20, i, r=20, size=24)
        d.text((x + 56, yy + row * 58), t, font=font("Medium", 32), fill=INK)
    footer(d)
    save(img, OUT, 2)


def step_rooms():
    img, d = canvas(SAND)
    y = header(d, 3, 1, "방·욕실·주차\n먼저 보세요")
    y = text_block(d, (80, y + 30),
                   "도면 옆 표에 Bedrooms · Bathrooms · Car가 적혀 있어요. "
                   "가격표에서는 (2 / 2 / 1)처럼 짧게 쓰기도 해요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("Bedrooms 2", "침실 2개"), ("Bathrooms 2", "욕실 2개"),
                         ("Car 1", "주차 1대")], label="샘플 도면의 표기")
    text_block(d, (80, y + 50),
               "+ MPR(Multi-Purpose Room)이나 Study가 붙어 있다면, "
               "정식 침실이 아닌 다용도 공간이라는 뜻이에요.",
               font("Regular", 34), fill=MUTED)
    footer(d)
    save(img, OUT, 3)


def step_area():
    img, d = canvas(SAND)
    y = header(d, 4, 2, "면적은 '실내'끼리\n비교하세요")
    # equation boxes
    top = y + 60
    boxes = [("Interior", "75㎡", "실내 면적", GREEN), ("Exterior", "12㎡", "발코니 등 야외", GOLD),
             ("Total", "87㎡", "합계", TERRA)]
    bw, gap = 270, 45
    for i, (en, val, ko, col) in enumerate(boxes):
        x = 80 + i * (bw + gap)
        d.rounded_rectangle((x, top, x + bw, top + 230), radius=24, fill=CREAM)
        d.rectangle((x, top, x + bw, top + 10), fill=col)
        d.text((x + bw // 2, top + 40), en, font=font("SemiBold", 30), fill=col, anchor="ma")
        d.text((x + bw // 2, top + 90), val, font=font("Bold", 60), fill=INK, anchor="ma")
        d.text((x + bw // 2, top + 172), ko, font=font("Regular", 28), fill=MUTED, anchor="ma")
        if i < 2:
            d.text((x + bw + gap // 2, top + 115), "+" if i == 0 else "=",
                   font=font("Bold", 48), fill=GREEN, anchor="mm")
    y = text_block(d, (80, top + 290),
                   "발코니가 넓으면 Total이 커 보이지만, 실제 생활하는 공간은 Interior예요.",
                   font("Regular", 36), fill=INK)
    card(d, y + 40, [("다른 집과 비교할 땐 Interior끼리", ""),
                     ("발코니는 깊이(폭)도 함께 확인", "")], label="체크 포인트")
    footer(d)
    save(img, OUT, 4)


def step_aspect():
    img, d = canvas(SAND)
    y = header(d, 5, 3, "향(Aspect)은\n나침반으로 확인")
    y = text_block(d, (80, y + 30),
                   "Aspect는 집이 바라보는 방향이에요. 도면의 위쪽이 항상 북쪽은 아니라서, "
                   "구석의 나침반(N 화살표)으로 확인해야 해요. 샘플 도면은 화살표가 아래를 가리키니 "
                   "거실·발코니 쪽이 북향(N)이에요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("N 북향", "하루 종일 볕이 잘 드는 편"), ("E 동향", "오전 햇살"),
                         ("W 서향", "오후 햇살, 여름엔 더울 수 있음"), ("S 남향", "직사광이 적은 편")],
             label="남반구 호주 기준")
    text_block(d, (80, y + 50), "한국의 '남향'이 호주에서는 '북향'이에요.",
               font("SemiBold", 34), fill=TERRA)
    footer(d)
    save(img, OUT, 5)


def step_location():
    img, d = canvas(SAND)
    y = header(d, 6, 4, "건물 안\n어디에 있는 집일까?")
    y = text_block(d, (80, y + 30),
                   "도면의 Level Plan(층 배치도)에 이 집의 위치가 색으로 표시돼요. "
                   "샘플 도면의 'Apartments 205, 305'는 같은 구조가 2층과 3층에 있다는 뜻이에요.",
                   font("Regular", 36), fill=INK)
    card(d, y + 50, [("코너 세대인가요?", "창이 많을수록 밝음"),
                     ("도로 쪽인가요?", "소음 확인"),
                     ("엘리베이터·쓰레기실과 거리", "편의 vs 소음"),
                     ("몇 층인가요?", "조망과 프라이버시")], label="위치에서 볼 것")
    footer(d)
    save(img, OUT, 6)


def step_details():
    img, d = canvas(SAND)
    y = header(d, 7, 5, "도면 속 디테일,\n이것까지 보면 완벽")
    y = card(d, y + 50, [("동선", "현관에서 주방·침실까지"),
                         ("수납", "옷장·창고 표시 위치"),
                         ("창문", "방마다 창이 있는지"),
                         ("가구 그림", "배치 예시일 뿐, 실제 크기 확인")],
             label="체크리스트")
    d.rounded_rectangle((80, y + 50, W - 80, y + 240), radius=28, fill=GREEN)
    text_block(d, (120, y + 90),
               "도면 구석의 Disclaimer 문구처럼, 분양 도면은 '참고용'이에요. "
               "최종 치수와 사양은 계약서(Contract)로 꼭 확인하세요.",
               font("Medium", 34), fill=SAND, max_w=W - 240)
    footer(d)
    save(img, OUT, 7)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "평면도,\n같이 봐드릴게요", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    y = text_block(d, (80, y + 30),
                   "고민 중인 집의 평면도를 DM으로 보내주시면\n위 5가지 기준으로 함께 짚어드려요.",
                   font("Regular", 38), fill=SAND)
    # Standard contact block (Andy's request 2026-12-16): use on every post's last slide
    top = H - 470
    d.line((80, top, W - 80, top), fill="#3A4A40", width=2)
    d.text((80, top + 45), "상담 문의", font=font("SemiBold", 34), fill=TERRA)
    contact = [("hojae@sweetrealty.com.au", SAND), ("0435 938 771", SAND),
               ("@hojae_sweetrealty", GOLD)]
    yy = top + 110
    for line, col in contact:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty",
           font=font("Regular", 28), fill="#B9B3A6")
    save(img, OUT, TOTAL)


if __name__ == "__main__":
    cover()
    overview()
    step_rooms()
    step_area()
    step_aspect()
    step_location()
    step_details()
    cta()
