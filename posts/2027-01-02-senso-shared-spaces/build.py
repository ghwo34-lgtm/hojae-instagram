"""Project post (프로젝트): SENSO, Epping — the shared spaces residents use together.

Run from the repo root:  python posts/2027-01-02-senso-shared-spaces/build.py
Photos: developer renders cropped from Andy's SENSO deck (knowledge/Senso PDF.pdf), text-free
areas only; kept in src/ because every .jpg directly in this folder is published. No prices on purpose.
Sources, checked 2027-01-02:
- apartments.com.au "The outdoor amenities elevating life at Senso, Epping" (4 Dec 2025): 479 homes,
  five buildings, 4,000+ sqm resident-only amenity, two rooftop pools (27 m lap pool beside heated spa;
  the other on a lower podium), rooftop cinema, sensory walk, gym, outdoor yoga, club lounge (private
  dining terrace, kitchenette, workspace, wine storage), alfresco kitchens, late 2028.
- apartments.com.au "Resort-style living shapes Senso" (29 Sep 2026): about 5 min walk to Epping Metro,
  late 2028. Listing page updated 1 Dec 2026: under construction.
- nsw.gov.au "Your strata levies, finances and insurance": levies normally quarterly, set in the AGM
  budget, calculated from unit entitlement; administrative and capital works funds.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 8
PEACH = "#F6D9B8"


def header(d, idx, title, tag="프로젝트 · SENSO Epping"):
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


def top_scrim(img, h=190, strength=120):
    over = Image.new("L", (1, h))
    for i in range(h):
        over.putpixel((0, i), int(strength * (1 - i / h) ** 1.2))
    img.paste(Image.new("RGB", (W, h), "#000000"), (0, 0), over.resize((W, h)))


def rounded_photo(img, name, xy, radius=28):
    ph = Image.open(OUT / "src" / name).convert("RGB")
    w, h = ph.size
    mask = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=radius * 2, fill=255)
    img.paste(ph, xy, mask.resize((w, h), Image.LANCZOS))
    return xy[1] + h


def cover():
    img, _ = canvas(TERRA)
    ph = 820
    img.paste(Image.open(OUT / "src" / "cinema.jpg").convert("RGB"), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, ph + 55), "토요일 프로젝트 · SENSO Epping", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 108), "현관문 밖에도\n우리 집이 이어져요", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 18), "에핑 SENSO의 '함께 쓰는 공간' 둘러보기",
               font("Regular", 36), fill=CREAM)
    d.text((80, H - 80), "이미지: Artist impression", font=font("Regular", 24), fill=PEACH)
    save(img, OUT, 1)


def glance():
    img, d = canvas(SAND)
    y = header(d, 2, "함께 쓰는 공간이\n4,000㎡가 넘어요")
    y = rounded_photo(img, "lobby.jpg", (80, y + 20))
    y = text_block(d, (80, y + 22),
                   "SENSO는 에핑에 짓고 있는 Off the plan(완공 전에 먼저 계약하는 새집) 프로젝트예요.",
                   font("Regular", 34), fill=INK)
    top = y + 14
    cells = [("4,000㎡ 이상", "입주민 전용 공간"), ("479세대", "5개 동으로 구성"),
             ("도보 약 5분", "에핑 메트로역까지"), ("2028년 말", "완공 예정, 바뀔 수 있어요")]
    cw, ch, g = 450, 132, 14
    for i, (a, b) in enumerate(cells):
        x, yy = 80 + (i % 2) * (cw + 20), top + (i // 2) * (ch + g)
        hot = i == 0
        d.rounded_rectangle((x, yy, x + cw, yy + ch), radius=24, fill=TERRA if hot else CREAM)
        d.text((x + 32, yy + 16), a, font=font("Bold", 42), fill=CREAM if hot else TERRA)
        d.text((x + 32, yy + 78), b, font=font("Medium", 29), fill=PEACH if hot else INK)
    source_line(d, "출처: apartments.com.au(2027년 1월 확인) · 이미지: Artist impression")
    footer(d)
    save(img, OUT, 2)


def space(idx, title, photo, rows):
    img, d = canvas(SAND)
    y = header(d, idx, title)
    y = rounded_photo(img, photo, (80, y + 20))
    card(d, y + 22, rows)
    source_line(d, "출처: apartments.com.au · 이미지: Artist impression · 계획은 바뀔 수 있어요")
    footer(d)
    save(img, OUT, idx)


def gather():
    img, d = canvas(SAND)
    y = header(d, 5, "③ 모임\n손님이 와도 넉넉하게")
    y = text_block(d, (80, y + 15),
                   "가족 생일이나 친구 모임이 있는 날, 우리 집 거실 대신 쓸 수 있는 공간들이에요.",
                   font("Regular", 36), fill=INK)
    card(d, y + 25, [("클럽 라운지", "프라이빗 다이닝 테라스와 간이 주방"),
                     ("업무 공간", "라운지 안에서 노트북 펴고 집중하기"),
                     ("야외 주방과 테라스", "여러 곳에 마련되는 바깥 식사 자리"),
                     ("루프탑 시네마", "표지에서 본, 하늘 아래 야외 영화관")])
    source_line(d, "출처: apartments.com.au · 계획은 바뀔 수 있어요")
    footer(d)
    save(img, OUT, 5)


def levy():
    img, d = canvas(SAND)
    y = header(d, 6, "함께 쓰는 공간은\n함께 관리해요")
    y = text_block(d, (80, y + 15),
                   "수영장 청소도, 정원 손질도 스트라타 레비(Strata levy, 아파트 공동 관리비)로 "
                   "운영돼요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 15, [("보통 3개월에 한 번 내요", "금액은 매년 소유자 총회 예산으로 정해요"),
                         ("집마다 몫이 달라요", "Unit entitlement(세대별 지분)에 따라 계산"),
                         ("통장은 두 개예요", "일상 관리용과 큰 공사 대비용")])
    callout(d, y + 15, "예산 짤 때 팁",
            "대출 상환액 옆에 예상 관리비도 한 줄 적어 두세요.")
    source_line(d, "출처: NSW Government 'Your strata levies, finances and insurance'")
    footer(d)
    save(img, OUT, 6)


def suits():
    img, d = canvas(SAND)
    y = header(d, 7, "이런 분께\n잘 맞아요")
    card(d, y + 35, [("운동을 집 가까이에서 하고 싶은 분", "수영장과 헬스장이 단지 안에"),
                     ("가족, 친구 모임이 잦은 분", "라운지와 야외 주방을 활용"),
                     ("집에서 일하는 날이 많은 분", "라운지 안에 업무 공간 계획"),
                     ("메트로로 출퇴근하는 분", "에핑 메트로역까지 걸어서 약 5분"),
                     ("이사까지 여유 있게 준비하는 분", "2028년 말 완공 예정")])
    source_line(d, "완공 시기와 시설 계획은 바뀔 수 있어요")
    footer(d)
    save(img, OUT, 7)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "어떤 공간이\n제일 마음에 드세요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "SENSO의 평면과 시설이 궁금하시면\n편하게 DM 주세요. 같이 살펴봐 드릴게요.",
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
    glance()
    space(3, "① 물\n옥상 수영장이 두 곳", "pool.jpg",
          [("27m 랩 풀(Lap pool)", "왕복하며 운동하기 좋은 긴 수영장"),
           ("바로 옆 온수 스파", "수영 후 따뜻하게 쉬어가기"),
           ("낮은 층 옥상의 두 번째 수영장", "포디움(건물 아래쪽 넓은 층) 위에 계획")])
    space(4, "② 쉼\n걷고, 운동하고, 쉬고", "garden.jpg",
          [("센서리 워크(Sensory walk)", "단지를 가로지르는 나무 데크 산책길"),
           ("헬스장", "운동 기구를 갖춘 입주민 전용 짐"),
           ("야외 요가와 명상 공간", "초록 식물과 햇빛이 있는 자리")])
    gather()
    levy()
    suits()
    cta()
