"""데이터 인사이트: Sydney house vs unit values, November 2026.

Run from the repo root:  python posts/2026-12-23-house-vs-unit/build.py
Sources (checked 2026-12-23):
- Cotality Home Value Index, 1 Dec 2026 release (data as at 30 Nov 2026):
  houses -2.4% month / -6.0% quarter / -13.4% year, median $1,403,117;
  units -1.1% / -3.1% / -7.1%, median $850,696; Sydney sales -32% on a year ago
  (3 months to November); downward pressure expected to continue into 2027.
- NAB Sydney property market insights, Nov 2026 (Cotality data): median 44 days on market.
- Cotality index methodology: units = strata title (apartments, villas, townhouses);
  houses = Torrens title; median = middle estimated value of all homes, not of sales.
- Rechecked 2026-12-30: still the latest monthly release; next one is due early January.
- RBA media release 2026-33 (8 Dec 2026): cash rate target 4.85%.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, INK, MUTED, NAVY, NAVY_MID, SAND, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 7
HVI = "출처: Cotality Home Value Index, 2026년 11월 30일 기준"
HOUSE, UNIT = NAVY, NAVY_MID


def header(d, idx, title, tag="시드니 데이터 인사이트"):
    topbar(d, idx, TOTAL)
    w = d.textlength(tag, font=font("Bold", 28)) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=NAVY)
    d.text((80 + w / 2, 183), tag, font=font("Bold", 28), fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=NAVY, spacing=1.3)


def source_line(d, text=HVI):
    d.text((80, H - 150), text, font=font("Regular", 24), fill=MUTED)


def takeaway(d, y, text):
    d.rounded_rectangle((80, y, W - 80, y + 130), radius=26, fill=NAVY)
    d.text((W / 2, y + 65), text, font=font("Bold", 38), fill=GOLD, anchor="mm")


def drop_bar(d, x, y, w, h, color):
    """Bar hanging down from the zero line, rounded only at its data end."""
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=color,
                        corners=(False, False, True, True))


def cover():
    img, d = canvas(NAVY)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 230), "시드니 데이터 인사이트 · 2026년 11월", font=font("SemiBold", 32), fill=GOLD)
    y = text_block(d, (80, 295), "시드니 집값,\n하우스와 유닛은\n다르게 움직였어요",
                   font("Bold", 88), fill=SAND, spacing=1.3)
    text_block(d, (80, y + 25), "같은 도시, 같은 1년인데\n숫자는 꽤 달랐어요.",
               font("Regular", 40), fill=SAND)
    # simple house + apartment silhouettes on a ground line
    g = H - 160
    d.polygon([(110, g - 170), (290, g - 300), (470, g - 170)], fill=SAND)
    d.rectangle((145, g - 170, 435, g), fill=SAND)
    d.rectangle((262, g - 95, 318, g), fill=NAVY)
    for x in (180, 350):
        d.rectangle((x, g - 130, x + 50, g - 80), fill=NAVY)
    d.rectangle((620, g - 430, 900, g), fill=NAVY_MID)
    for r in range(5):
        for c in range(3):
            x, yy = 655 + c * 80, g - 395 + r * 72
            d.rectangle((x, yy, x + 50, yy + 42), fill=NAVY)
    d.rectangle((80, g, W - 80, g + 4), fill=GOLD)
    footer(d, dark=True)
    save(img, OUT, 1)


def one_year():
    img, d = canvas(SAND)
    y = header(d, 2, "1년 동안\n얼마나 달라졌을까요?")
    top, bottom = y + 35, H - 350
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    d.text((120, top + 32), "시드니 주택 가치 변화 (2026년 11월까지 1년)", font=font("SemiBold", 30), fill=MUTED)
    zero = top + 160
    scale = (bottom - zero - 95) / 13.4
    for x, name, val, col in [(210, "하우스 (단독주택 등)", 13.4, HOUSE), (610, "유닛 (아파트 등)", 7.1, UNIT)]:
        d.text((x + 130, zero - 58), name, font=font("SemiBold", 34), fill=INK, anchor="ma")
        drop_bar(d, x, zero, 260, val * scale, col)
        d.text((x + 130, zero + val * scale + 14), f"-{val}%", font=font("Bold", 56), fill=INK, anchor="ma")
    d.line((130, zero, W - 130, zero), fill=MUTED, width=2)
    takeaway(d, H - 320, "유닛의 하락 폭은 하우스의 절반 정도")
    source_line(d)
    footer(d)
    save(img, OUT, 2)


def recent():
    img, d = canvas(SAND)
    y = header(d, 3, "최근 석 달도\n비슷한 모습이에요")
    top, bottom = y + 35, H - 350
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    x = 120
    for name, col in [("하우스", HOUSE), ("유닛", UNIT)]:
        d.rounded_rectangle((x, top + 38, x + 28, top + 66), radius=6, fill=col)
        d.text((x + 42, top + 33), name, font=font("SemiBold", 30), fill=INK)
        x += 190
    zero = top + 180
    scale = (bottom - zero - 85) / 6.0
    for gx, label, vals in [(150, "최근 1개월", (2.4, 1.1)), (570, "최근 3개월", (6.0, 3.1))]:
        d.text((gx + 180, zero - 56), label, font=font("SemiBold", 34), fill=INK, anchor="ma")
        for i, (v, col) in enumerate(zip(vals, (HOUSE, UNIT))):
            bx = gx + i * 185
            drop_bar(d, bx, zero, 175, v * scale, col)
            d.text((bx + 87, zero + v * scale + 12), f"-{v}%", font=font("Bold", 46), fill=INK, anchor="ma")
    d.line((130, zero, W - 130, zero), fill=MUTED, width=2)
    takeaway(d, H - 320, "기간을 바꿔 봐도 유닛이 덜 내렸어요")
    source_line(d)
    footer(d)
    save(img, OUT, 3)


def median():
    img, d = canvas(SAND)
    y = header(d, 4, "그럼 11월 말 가격대는\n어느 정도일까요?")
    top = y + 35
    d.rounded_rectangle((80, top, W - 80, top + 385), radius=28, fill=CREAM)
    full = W - 240
    yy = top + 45
    for name, val, col in [("하우스", 1403117, HOUSE), ("유닛", 850696, UNIT)]:
        d.text((120, yy), f"{name} 중위값", font=font("SemiBold", 34), fill=INK)
        d.text((W - 120, yy - 8), f"${val:,}", font=font("Bold", 46), fill=INK, anchor="ra")
        d.rounded_rectangle((120, yy + 65, 120 + full * val / 1403117, yy + 125), radius=10,
                            fill=col, corners=(False, True, True, False))
        yy += 170
    text_block(d, (80, top + 415),
               "중위값(Median)은 집들의 추정 가치를 줄 세웠을 때 한가운데 값이에요. "
               "유닛에는 아파트와 타운하우스가 함께 들어가요.",
               font("Regular", 34), fill=INK)
    takeaway(d, H - 320, "두 가격의 차이는 약 55만 달러")
    source_line(d)
    footer(d)
    save(img, OUT, 4)


def pace():
    img, d = canvas(SAND)
    y = header(d, 5, "집이 팔리는 속도도\n살펴볼게요")
    top = y + 40
    for big, title, body in [
        ("44일", "팔리기까지 걸린 기간", "매물로 나와 팔릴 때까지\n걸린 날의 중간값이에요."),
        ("-32%", "거래량, 1년 전 대비", "9~11월 석 달 동안의\n시드니 추정 거래량이에요."),
    ]:
        d.rounded_rectangle((80, top, W - 80, top + 240), radius=28, fill=CREAM)
        d.text((270, top + 120), big, font=font("Bold", 92), fill=NAVY, anchor="mm")
        d.line((470, top + 45, 470, top + 195), fill="#D8CDB9", width=2)
        d.text((510, top + 42), title, font=font("Bold", 36), fill=INK)
        text_block(d, (510, top + 100), body, font("Regular", 32), fill=MUTED, max_w=450)
        top += 264
    takeaway(d, H - 320, "비교하고 고민할 시간이 있는 시장")
    source_line(d, "출처: Cotality(거래량), NAB·Cotality 시드니 리포트(판매 기간), 2026년 11월")
    footer(d)
    save(img, OUT, 5)


def how_to_use():
    img, d = canvas(SAND)
    y = header(d, 6, "이 숫자,\n이렇게 활용해 보세요")
    top = y + 40
    for i, (title, body) in enumerate([
        ("같은 종류끼리 비교하기", "'시드니 집값' 하나로 보지 말고\n하우스와 유닛을 나눠서 보세요."),
        ("우리 동네 거래로 확인하기", "관심 동네의 최근 비슷한 집 거래를\n3개 이상 찾아보면 감이 와요."),
        ("예산은 여유 있게 잡기", "기준금리는 4.85%예요. Cotality는 2027년에도\n가격 하락 압력이 이어질 수 있다고 봐요."),
    ], 1):
        d.rounded_rectangle((80, top, W - 80, top + 210), radius=26, fill=CREAM)
        d.ellipse((115, top + 32, 175, top + 92), fill=NAVY)
        d.text((145, top + 62), str(i), font=font("Bold", 32), fill=CREAM, anchor="mm")
        d.text((205, top + 36), title, font=font("Bold", 38), fill=INK)
        text_block(d, (205, top + 94), body, font("Regular", 32), fill=MUTED, max_w=W - 310)
        top += 232
    source_line(d, "출처: RBA(2026년 12월 8일 발표), Cotality(2026년 12월 1일 발표)")
    footer(d)
    save(img, OUT, 6)


def cta():
    img, d = canvas(NAVY)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "우리 동네 숫자도\n궁금하신가요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "관심 있는 동네와 집 종류를 DM으로 보내주세요.\n최근 거래를 같이 살펴볼게요.",
               font("Regular", 38), fill=SAND)
    top = H - 470
    d.line((80, top, W - 80, top), fill="#46556E", width=2)
    d.text((80, top + 45), "상담 문의", font=font("SemiBold", 34), fill=GOLD)
    yy = top + 110
    for line, col in [("hojae@sweetrealty.com.au", SAND), ("0435 938 771", SAND),
                      ("@hojae_sweetrealty", GOLD)]:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty",
           font=font("Regular", 28), fill="#B9B3A6")
    save(img, OUT, TOTAL)


if __name__ == "__main__":
    for slide in (cover, one_year, recent, median, pace, how_to_use, cta):
        slide()
