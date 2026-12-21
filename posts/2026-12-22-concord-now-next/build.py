"""Project post (프로젝트): Concord Central — what is there now, what comes next.

Run from the repo root:  python posts/2026-12-22-concord-now-next/build.py
Photos: developer renders cropped from Andy's deck (knowledge/concord_central PDF.pdf),
text-free areas only. Walking times (4 / 6 min) come from the map in that deck.
Developer facts: billbergia.com.au (276 homes in the first stage, 1,336 in total,
2029 completion target, ~4,000 sqm park, supermarket, childcare), checked 2026-12-22.
Official facts: nsw.gov.au (Metro West opening 2032, Olympic Park-Hunter Street 15 min),
sydneymetro.info (North Strathfield T9 interchange), NSW Planning Portal
SSD-81999457 (at Assessment stage), nsw.gov.au off-the-plan page (sunset clause). No prices on purpose.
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
    ph = Image.open(OUT / name).convert("RGB")
    crop_h = round(ph.width * size[1] / size[0])
    ph = ph.crop((0, ph.height - crop_h, ph.width, ph.height)).resize(size, Image.LANCZOS)
    mask = Image.new("L", (size[0] * 2, size[1] * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1),
                                           radius=radius * 2, fill=255)
    img.paste(ph, xy, mask.resize(size, Image.LANCZOS))


def header(d, idx, title, tag="프로젝트 · Concord Central"):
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
    img.paste(Image.open(OUT / "photo_cover.jpg").convert("RGB"), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, ph + 60), "화요일 프로젝트 · Concord Central", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 115), "역은 이미 있고,\n동네는 새로 생겨요", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 22), "콩코드 센트럴을 '지금'과 '앞으로'로 나눠 봤어요.",
               font("Regular", 36), fill=CREAM)
    save(img, OUT, 1)


def overview():
    img, d = canvas(SAND)
    y = header(d, 2, "새 아파트는\n두 개의 시간으로 보세요")
    y = text_block(d, (80, y + 30),
                   "Off the plan은 완공 전에 먼저 계약하는 새 집이에요. "
                   "그래서 지금 누리는 것과 앞으로 더해질 것을 나눠 보면 좋아요.",
                   font("Regular", 36), fill=INK)
    top, bottom, mid = y + 50, y + 520, W // 2
    cols = [(80, mid - 12, CREAM, TERRA, INK, "지금 있는 것",
             ["Concord West역", "T9 노선", "동네 학교와 상점", "Bicentennial Park"]),
            (mid + 12, W - 80, TERRA, PEACH, CREAM, "앞으로 생길 것",
             ["Metro West", "단지 중앙 공원", "슈퍼마켓·카페", "어린이집"])]
    for x0, x1, bg, head, ink, label, items in cols:
        d.rounded_rectangle((x0, top, x1, bottom), radius=28, fill=bg)
        d.text((x0 + 40, top + 40), label, font=font("Bold", 38), fill=head)
        yy = top + 130
        for it in items:
            d.text((x0 + 40, yy), it, font=font("SemiBold", 36), fill=ink)
            yy += 78
    footer(d)
    save(img, OUT, 2)


def now():
    img, d = canvas(SAND)
    y = header(d, 3, "지금: 기차역이\n바로 옆에 있어요")
    y = text_block(d, (80, y + 30),
                   "단지는 Concord West역과 맞닿은 자리에 계획돼 있어요. "
                   "역과 동네 생활은 완공을 기다리지 않아도 직접 가서 볼 수 있어요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 45, [("Concord West역 도보 약 4분", "T9 Northern Line 이용"),
                         ("한 정거장 옆이 Rhodes", "반대쪽 한 정거장은 North Strathfield"),
                         ("Bicentennial Park가 가까워요", "주말 산책 코스로 걸어 보세요")],
             label="이미 있는 생활권")
    source_line(d, "도보 시간: 개발사 자료 기준")
    footer(d)
    save(img, OUT, 3)


def metro():
    img, d = canvas(SAND)
    y = header(d, 4, "앞으로 ①\n2032년, 메트로가 더해져요")
    y = text_block(d, (80, y + 18),
                   "Sydney Metro West는 Westmead와 시티 Hunter Street를 잇는 새 노선이에요. "
                   "2032년 개통을 목표로 공사 중이에요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 26, [("North Strathfield에 메트로역 신설", "지금 있는 기차역 바로 옆, T9 환승"),
                         ("단지에서 도보 약 6분", "개발사 자료 기준")],
             label="콩코드 센트럴에서는")
    callout(d, y + 20, "얼마나 빨라지나요?",
            "Sydney Olympic Park ↔ Hunter Street 15분 예정.\n"
            "North Strathfield는 그 사이에 있는 역이에요.")
    source_line(d, "출처: NSW Government · Sydney Metro (2026년 12월 확인)")
    footer(d)
    save(img, OUT, 4)


def precinct():
    img, d = canvas(SAND)
    y = header(d, 5, "앞으로 ②\n단지 안에 동네가 생겨요")
    tw, th, top = 449, 250, y + 25
    rounded_photo(img, "photo_park.jpg", (80, top), (tw, th))
    rounded_photo(img, "photo_pool.jpg", (W - 80 - tw, top), (tw, th))
    y = card(d, top + th + 20, [("약 4,000㎡ 새 공원", "놀이터와 미니 스포츠 필드 포함"),
                                ("슈퍼마켓 · 카페 · 어린이집", "역으로 바로 이어지는 상가 계획"),
                                ("1차 Sky Village 276세대", "전체 8개 동 1,336세대 · 2029년 완공 목표")])
    source_line(d, "개발사 Billbergia 발표 계획 기준 · 이미지: Artist impression")
    footer(d)
    save(img, OUT, 5)


def check():
    img, d = canvas(SAND)
    y = header(d, 6, "'앞으로'는\n시기까지 물어보세요")
    y = card(d, y + 20, [("지금 승인은 어느 단계인가요?", "NSW Planning Portal에서 누구나 확인"),
                         ("내가 입주할 때 열리는 시설은?", "공원·상가·수영장이 몇 차에 포함되는지"),
                         ("계약서의 Sunset date는 언제인가요?", "등기나 입주 허가가 나와야 하는 계약상 기한")],
             label="상담 때 물어볼 3가지")
    callout(d, y + 20, "콩코드 센트럴은?",
            "NSW 주정부가 개발 계획을 심사하는 단계예요.\n세부 내용은 바뀔 수 있어요.")
    source_line(d, "출처: NSW Planning Portal SSD-81999457 (2026년 12월 초 기준)")
    footer(d)
    save(img, OUT, 6)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "지금의 동네부터\n같이 걸어 볼까요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "콩코드 센트럴의 평면과 단계별 일정이\n궁금하시면 편하게 DM 주세요.",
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
    overview()
    now()
    metro()
    precinct()
    check()
    cta()
