"""Project post (프로젝트): Grandeur of Epping — home mix and metro access opposite Epping station.

Run from the repo root:  python posts/2026-12-29-grandeur-epping/build.py
Photos: developer CGIs from Andy's folder "Epping - Grandeur/CGI" (added 2026-12-29 for this post),
cropped into src/ because every .jpg directly in this folder is published. No prices on purpose.
Sources, checked 2026-12-29:
- City of Parramatta assessment report DA/61/2018/C (21 Aug 2026, PPSSCC-804), applicant DGS Epping
  Development: 21 storeys, original mix 46/70/14/0 = 130, proposed 17/65/38/2 = 122. The report
  recommends approval; the panel's decision was NOT found, so the mix is labelled as a proposal.
- dgsgroups.com.au (developer): 122 units, 21 storeys. It lists 2026-2029 as the development period
  (page last edited June 2026) and apartments.com.au says early 2029; the slide uses 2030 as Andy,
  the selling agent, advised on 2026-12-29.
- grandeurepping.com.au: 1, 2 and 3 bedroom homes, two levels of cafes/shops, rooftop garden.
- apartments.com.au (48-53 Beecroft Rd listing): 120 m from Epping interchange.
- City of Parramatta: Epping Town Centre Master Plan endorsed 13 Oct 2025 (long-term, funding dependent).
- Metro station order: Metro North West & Bankstown Line.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 8
PEACH = "#F6D9B8"


def header(d, idx, title, tag="프로젝트 · Grandeur of Epping"):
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


def source_line(d, text):
    d.text((80, H - 150), text, font=font("Regular", 24), fill=MUTED)


def top_scrim(img, h=190, strength=150):
    over = Image.new("L", (1, h))
    for i in range(h):
        over.putpixel((0, i), int(strength * (1 - i / h) ** 1.2))
    img.paste(Image.new("RGB", (W, h), "#000000"), (0, 0), over.resize((W, h)))


def rounded_photo(img, name, xy, size, radius=28):
    ph = Image.open(OUT / "src" / name).convert("RGB")
    y0 = (ph.height - size[1]) // 2
    ph = ph.crop((0, y0, size[0], y0 + size[1]))
    mask = Image.new("L", (size[0] * 2, size[1] * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1),
                                           radius=radius * 2, fill=255)
    img.paste(ph, xy, mask.resize(size, Image.LANCZOS))


def cover():
    img, _ = canvas(TERRA)
    ph = 840
    img.paste(Image.open(OUT / "src" / "cover.jpg").convert("RGB"), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, ph + 55), "화요일 프로젝트 · Grandeur of Epping", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 108), "에핑역 맞은편에\n들어설 새 집", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 18), "Grandeur of Epping, 위치와 집 구성을 같이 볼게요.",
               font("Regular", 36), fill=CREAM)
    d.text((80, H - 80), "이미지: Artist impression", font=font("Regular", 24), fill=PEACH)
    save(img, OUT, 1)


def glance():
    img, d = canvas(SAND)
    y = header(d, 2, "Grandeur of Epping은\n어떤 곳이에요?")
    y += 20
    rounded_photo(img, "street.jpg", (80, y), (920, 300))
    y = text_block(d, (80, y + 325),
                   "Beecroft Road와 Rawson Street 사이에 계획된 Off the plan "
                   "(완공 전에 먼저 계약하는 새집) 프로젝트예요.",
                   font("Regular", 34), fill=INK)
    top = y + 20
    cells = [("약 120m", "에핑역(메트로·기차)까지"), ("21층", "아래층에 카페와 상점"),
             ("122세대", "1·2·3베드룸 중심"), ("2030년", "완공 예정, 바뀔 수 있어요")]
    cw, ch, g = 450, 142, 16
    for i, (a, b) in enumerate(cells):
        x, yy = 80 + (i % 2) * (cw + 20), top + (i // 2) * (ch + g)
        hot = i == 0
        d.rounded_rectangle((x, yy, x + cw, yy + ch), radius=24, fill=TERRA if hot else CREAM)
        d.text((x + 32, yy + 20), a, font=font("Bold", 44), fill=CREAM if hot else TERRA)
        d.text((x + 32, yy + 84), b, font=font("Medium", 29), fill=PEACH if hot else INK)
    d.text((80, H - 135), "출처: DGS Property Groups(층수·세대수) · apartments.com.au(거리) · 이미지: Artist impression",
           font=font("Regular", 24), fill=MUTED)
    footer(d)
    save(img, OUT, 2)


def look():
    img, d = canvas(SAND)
    y = header(d, 3, "이미지로 먼저\n둘러볼까요?")
    top = y + 30
    items = [("living.jpg", "거실과 주방", "밝은 나무 톤 마감"),
             ("balcony.jpg", "발코니", "거실에서 바로 이어져요"),
             ("rooftop.jpg", "옥상 정원", "입주민이 함께 쓰는 공간"),
             ("retail.jpg", "카페와 상점", "아래층에서 바로")]
    for i, (f, a, b) in enumerate(items):
        x, yy = 80 + (i % 2) * 470, top + (i // 2) * 350
        d.rounded_rectangle((x, yy, x + 450, yy + 330), radius=28, fill=CREAM)
        rounded_photo(img, f, (x, yy), (450, 225))
        d.text((x + 28, yy + 235), a, font=font("SemiBold", 34), fill=INK)
        d.text((x + 28, yy + 281), b, font=font("Regular", 28), fill=MUTED)
    source_line(d, "이미지: Artist impression · 마감과 구조는 세대마다 다를 수 있어요")
    footer(d)
    save(img, OUT, 3)


def metro():
    img, d = canvas(SAND)
    y = header(d, 4, "갈아타지 않고\n시티까지 한 번에")
    y = text_block(d, (80, y + 20), "에핑에서 메트로를 타면 몇 정거장일까요?",
                   font("Regular", 36), fill=INK)
    top, bottom = y + 30, H - 175
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    stops = [("Epping", "출발"), ("Macquarie University", "1정거장"), ("Macquarie Park", "2정거장"),
             ("Chatswood", "4정거장"), ("Victoria Cross (North Sydney)", "6정거장"),
             ("Barangaroo", "7정거장"), ("Martin Place", "8정거장"), ("Central", "10정거장")]
    gap = (bottom - top - 120) / (len(stops) - 1)
    x = 160
    d.line((x, top + 60, x, bottom - 60), fill=TERRA, width=10)
    for i, (n, note) in enumerate(stops):
        cy = top + 60 + gap * i
        here = i == 0
        if here:
            d.rounded_rectangle((110, cy - 38, W - 110, cy + 38), radius=38, fill=TERRA)
        r = 14
        d.ellipse((x - r, cy - r, x + r, cy + r), fill=CREAM, outline=GOLD if here else TERRA, width=6)
        d.text((210, cy), n, font=font("Bold" if here else "SemiBold", 36),
               fill=CREAM if here else INK, anchor="lm")
        d.text((W - 150, cy), note, font=font("SemiBold", 32),
               fill=PEACH if here else TERRA, anchor="rm")
    source_line(d, "주요 역만 표시했어요. 이스트우드·로즈 방면은 같은 역에서 T9 기차를 타요.")
    footer(d)
    save(img, OUT, 4)


def mix():
    img, d = canvas(SAND)
    y = header(d, 5, "가족이 살 만한 집을\n늘린 구성이에요")
    y = text_block(d, (80, y + 20),
                   "처음 승인된 계획과 올해 변경안을 비교하면, 3베드 이상이 14세대에서 "
                   "40세대로 늘었어요.", font("Regular", 36), fill=INK)
    top = y + 30
    bottom = H - 180
    d.rounded_rectangle((80, top, W - 80, bottom), radius=28, fill=CREAM)
    f = font("Medium", 28)
    lx = 120
    for col, lab in [("#CDBD9F", "처음 계획 (130세대)"), (TERRA, "변경안 (122세대)")]:
        d.rounded_rectangle((lx, top + 38, lx + 26, top + 64), radius=6, fill=col)
        d.text((lx + 38, top + 51), lab, font=f, fill=INK, anchor="lm")
        lx += 60 + d.textlength(lab, font=f) + 30
    rows = [("1베드", 46, 17), ("2베드", 70, 65), ("3베드", 14, 38), ("4베드", 0, 2)]
    row_h = (bottom - top - 110) / 4
    x0, unit = 260, 620 / 70
    for i, (lab, a, b) in enumerate(rows):
        cy = top + 92 + row_h * (i + 0.5)
        d.text((120, cy), lab, font=font("SemiBold", 36), fill=INK, anchor="lm")
        for val, yy, col, tc in [(a, cy - 38, "#CDBD9F", MUTED), (b, cy + 4, TERRA, TERRA)]:
            if val:
                d.rounded_rectangle((x0, yy, x0 + max(val * unit, 12), yy + 34), radius=6, fill=col)
            d.text((x0 + val * unit + 16, yy + 17), str(val), font=font("Bold", 30), fill=tc, anchor="lm")
    source_line(d, "출처: City of Parramatta 심사 보고서(2026년 8월) · 최종 구성은 달라질 수 있어요")
    footer(d)
    save(img, OUT, 5)


def town():
    img, d = canvas(SAND)
    y = header(d, 6, "에핑 중심가도\n새 그림을 그리고 있어요")
    y = text_block(d, (80, y + 20),
                   "파라마타 시의회가 2025년 10월 에핑 타운센터 마스터플랜(동네의 장기 밑그림)을 "
                   "채택했어요.", font("Regular", 36), fill=INK)
    y = card(d, y + 25, [("Rawson Street를 걷기 좋은 거리로", "카페와 상점, 넓은 보도와 나무"),
                         ("주차장 자리에 타운 스퀘어", "Epping Civic Place, 주차장은 지하로"),
                         ("Boronia Park까지 골목길 연결", "Beecroft Road에서 공원으로")],
             label="마스터플랜에 담긴 내용")
    source_line(d, "출처: City of Parramatta · 장기 계획이라 시기와 내용은 달라질 수 있어요")
    footer(d)
    save(img, OUT, 6)


def prepare():
    img, d = canvas(SAND)
    y = header(d, 7, "입주까지 남은 시간,\n이렇게 써보세요")
    y = text_block(d, (80, y + 20),
                   "완공까지 여유가 있다는 건, 차근차근 준비할 시간이 있다는 뜻이기도 해요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 30, [("우리 가족에게 맞는 방 개수 정하기", "몇 년 뒤 아이 나이와 재택근무까지 생각해서"),
                         ("잔금 때 필요한 돈 미리 계산하기", "잔금 대출, 인지세, 이사 비용"),
                         ("출퇴근 시간에 에핑역 이용해 보기", "평일 아침 메트로를 직접 타보기")],
             label="지금부터 할 수 있는 3가지")
    footer(d)
    save(img, OUT, 7)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "에핑의 새 집,\n같이 살펴볼까요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "Grandeur of Epping의 평면과 일정이 궁금하시면\n편하게 DM 주세요.",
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
    for make in (cover, glance, look, metro, mix, town, prepare, cta):
        make()
