"""Project post (프로젝트): Melrose Central — buying a finished new apartment vs off the plan.

Run from the repo root:  python posts/2026-12-26-melrose-ready-now/build.py
Photos: developer renders cropped from Andy's deck (knowledge/melrose_01_합치기.pdf),
text-free areas only; kept in src/ because every .jpg in this folder is published as a slide. No prices on purpose.
Sources, checked 2026-12-26:
- melrosecentral.com.au / melrosecentral.srmresidential.com.au: apartments complete, 1-3 bed,
  podium park with BBQ and play areas.
- Deicorp release 2026-08-31 (Medianet): centre officially opened, Coles open since 8 July,
  about 30,000 sqm over four levels, tenant names.
- schoolinfrastructure.nsw.gov.au: Melrose Park High School on track for Day 1 Term 1 2027 (Years 7-8).
- revenue.nsw.gov.au: duty due at settlement or 3 months after contract, whichever is first;
  eligible off the plan owner-occupiers can defer up to 15 months from contract, or to settlement.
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


def top_scrim(img, h=190, strength=170):
    over = Image.new("L", (1, h))
    for i in range(h):
        over.putpixel((0, i), int(strength * (1 - i / h) ** 1.2))
    img.paste(Image.new("RGB", (W, h), "#000000"), (0, 0), over.resize((W, h)))


def rounded_photo(img, name, xy, size, radius=28):
    ph = Image.open(OUT / "src" / name).convert("RGB")
    crop_h = round(ph.width * size[1] / size[0])
    ph = ph.crop((0, ph.height - crop_h, ph.width, ph.height)).resize(size, Image.LANCZOS)
    mask = Image.new("L", (size[0] * 2, size[1] * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1),
                                           radius=radius * 2, fill=255)
    img.paste(ph, xy, mask.resize(size, Image.LANCZOS))


def header(d, idx, title, tag="프로젝트 · Melrose Central"):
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


def cover():
    img, _ = canvas(TERRA)
    ph = 800
    img.paste(Image.open(OUT / "src" / "photo_cover.jpg").convert("RGB"), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, ph + 60), "토요일 프로젝트 · Melrose Central", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 115), "새 아파트인데,\n이미 다 지어졌어요", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 22), "멜로즈 센트럴로 알아보는 '완공된 새집'의 매력",
               font("Regular", 36), fill=CREAM)
    save(img, OUT, 1)


def compare():
    img, d = canvas(SAND)
    y = header(d, 2, "새 아파트를 사는\n두 가지 방법")
    y = text_block(d, (80, y + 25),
                   "완공 전에 계약하는 Off the plan, 그리고 다 지어진 뒤 고르는 완공 신축. "
                   "둘 다 새집이지만 순서가 달라요.",
                   font("Regular", 36), fill=INK)
    top, col1, col2 = y + 45, 250, 660
    rows = [("집 확인", ["도면과", "모델하우스"], ["살 집에", "직접 가서"]),
            ("이사", ["완공 후", "잔금 치르고"], ["잔금 치르면", "바로"]),
            ("고르는 폭", ["초기일수록", "넓은 선택"], ["남아 있는", "세대 중에서"])]
    head_h, row_h = 100, 150
    bottom = top + head_h + row_h * len(rows)
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    d.rounded_rectangle((col2 - 25, top, W - 80, bottom), radius=28, fill=TERRA)
    d.text((col1 + 25, top + 30), "Off the plan", font=font("Bold", 36), fill=TERRA)
    d.text((col2 + 15, top + 30), "완공 신축", font=font("Bold", 36), fill=PEACH)
    for i, (label, a, b) in enumerate(rows):
        yy = top + head_h + row_h * i
        d.line((110, yy, col2 - 55, yy), fill="#DDD2BF", width=2)
        d.line((col2 + 15, yy, W - 110, yy), fill="#D58A6B", width=2)
        d.text((115, yy + 54), label, font=font("SemiBold", 30), fill=MUTED)
        for k in range(2):
            d.text((col1 + 25, yy + 28 + 48 * k), a[k], font=font("SemiBold", 35), fill=INK)
            d.text((col2 + 15, yy + 28 + 48 * k), b[k], font=font("SemiBold", 35), fill=CREAM)
    footer(d)
    save(img, OUT, 2)


def see_it():
    img, d = canvas(SAND)
    y = header(d, 3, "매력 ①\n살 집을 직접 보고 골라요")
    top, th = y + 20, 230
    rounded_photo(img, "photo_kitchen.jpg", (80, top), (W - 160, th))
    card(d, top + th + 20, [("거실에 들어오는 햇빛", "오전과 오후, 시간을 바꿔서 한 번 더"),
                            ("창밖 풍경과 소리", "창문을 열었을 때와 닫았을 때 비교"),
                            ("우리 집 가구가 들어갈 자리", "줄자로 소파·침대·냉장고 자리 재보기")])
    source_line(d, "이미지: Artist impression")
    footer(d)
    save(img, OUT, 3)


def timing():
    img, d = canvas(SAND)
    y = header(d, 4, "매력 ②\n이사 날짜가 또렷해요")
    y = text_block(d, (80, y + 15),
                   "계약서에 적힌 잔금일(Settlement, 집값을 다 내고 열쇠를 받는 날)에 맞춰 "
                   "이사와 렌트 종료 시기를 계획할 수 있어요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 22, [("완공 신축", "잔금일과 계약 후 3개월 중 빠른 날까지"),
                         ("Off the plan", "실거주 등 요건이 맞으면 계약 후 최대 15개월까지 연기 신청")],
             label="인지세(집 살 때 주정부에 내는 세금) 내는 시기")
    callout(d, y + 15, "미리 준비하면 편해요",
            "완공 신축은 일정이 빠른 만큼, 대출 사전 승인과 인지세 예산을 "
            "먼저 챙겨 두면 한결 여유로워요.")
    source_line(d, "출처: Revenue NSW (2026년 12월 확인) · 연기 중에도 잔금일이 먼저 오면 그때 납부")
    footer(d)
    save(img, OUT, 4)


def town():
    img, d = canvas(SAND)
    y = header(d, 5, "매력 ③\n동네가 벌써 움직여요")
    y = text_block(d, (80, y + 15),
                   "멜로즈 센트럴은 집 아래층 타운센터가 올해 8월 정식으로 문을 열었어요. "
                   "입주 첫날부터 생활이 이어져요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 22, [("Coles (7월 8일 오픈)", None),
                         ("Myhealth 병원 · TerryWhite 약국", None),
                         ("World Gym · 키즈 놀이공간 iPlay", None)],
             label="타운센터에서 만나는 곳")
    callout(d, y + 15, "그리고 2027년 1학기",
            "공립 멜로즈 파크 하이스쿨이 Year 7·8 학생들과 함께 개교할 예정이에요.")
    source_line(d, "출처: Deicorp 발표(2026년 8월) · School Infrastructure NSW(2026년 12월 확인)")
    footer(d)
    save(img, OUT, 5)


def choose():
    img, d = canvas(SAND)
    y = header(d, 6, "나에게 맞는 새집은\n어느 쪽일까요?")
    y = card(d, y + 35, [("렌트 만기에 맞춰 이사하고 싶은 분", None),
                         ("직접 보고 나서 결정해야 마음 편한 분", None),
                         ("장보기·병원이 가까운 생활이 우선인 분", None)],
             label="완공 신축이 잘 맞아요")
    card(d, y + 25, [("이사까지 1~2년 이상 여유가 있는 분", None),
                         ("층과 방향, 구조를 폭넓게 고르고 싶은 분", None),
                         ("자금을 천천히 모으며 준비하는 분", None)],
             label="Off the plan이 잘 맞아요")
    footer(d)
    save(img, OUT, 6)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "완공된 집,\n같이 보러 가실래요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "멜로즈 센트럴에서 지금 볼 수 있는 집이\n궁금하시면 편하게 DM 주세요.",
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
    cover()
    compare()
    see_it()
    timing()
    town()
    choose()
    cta()
