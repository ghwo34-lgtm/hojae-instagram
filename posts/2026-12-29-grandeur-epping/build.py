"""Project post (프로젝트): Grandeur of Epping — home mix and metro access opposite Epping station.

Run from the repo root:  python posts/2026-12-29-grandeur-epping/build.py
Drawn illustration only (no renders to hand); the cover says so. No prices on purpose.
Sources, checked 2026-12-29:
- City of Parramatta assessment report DA/61/2018/C (21 Aug 2026, PPSSCC-804), applicant DGS Epping
  Development: 21 storeys, original mix 46/70/14/0 = 130, proposed 17/65/38/2 = 122. The report
  recommends approval; the panel's decision was NOT found, so the mix is labelled as a proposal.
- dgsgroups.com.au (developer): 122 units, 21 storeys, development period 2026-2029.
- grandeurepping.com.au: 1, 2 and 3 bedroom homes, two levels of cafes/shops, rooftop garden.
  Its terms forbid republishing site images without written consent, so none are used here.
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
TOTAL = 7
PEACH = "#F6D9B8"
LIGHT = "#F6D98A"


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


def scene(h):
    """Generic 21-level tower on a podium, with a metro train in front."""
    s = 2
    im = Image.new("RGB", (W * s, h * s), SAND)
    d = ImageDraw.Draw(im)

    def rect(x0, y0, x1, y1, c, r=0):
        d.rounded_rectangle((x0 * s, y0 * s, x1 * s - 1, y1 * s - 1), radius=r * s, fill=c)

    def tree(x, base, r, c=GREEN):
        rect(x - 5, base - r, x + 5, base, "#5B4630")
        d.ellipse(((x - r) * s, (base - r * 2.7) * s, (x + r) * s, (base - r * 0.7) * s), fill=c)

    d.ellipse((810 * s, 170 * s, 930 * s, 290 * s), fill=GOLD)
    base = h - 150
    for x, w, t in [(0, 120, 250), (130, 110, 330), (250, 90, 200), (770, 130, 230),
                    (900, 80, 160), (980, 100, 290)]:
        rect(x, base - t, x + w, base, "#DFD2BA")
    # tower: 18 levels over a 3-level podium
    x0, x1, fl, pod = 415, 665, 27, 38
    ptop = base - 3 * pod
    top = ptop - 18 * fl
    rect(x0, top, x1, ptop, CREAM)
    rect(x0 - 6, top - 6, x1 + 6, top + 4, TERRA)
    for f in range(18):
        y = top + 8 + f * fl
        for i in range(4):
            wx = x0 + 12 + i * 58
            rect(wx, y, wx + 52, y + 13, LIGHT if (f * 3 + i * 5) % 7 in (0, 2, 5) else "#A9B7AC")
            rect(wx - 2, y + 13, wx + 54, y + 19, TERRA if (f // 3 + i) % 2 else "#8C9A8F")
    rect(345, ptop, 735, base, GREEN)
    rect(337, ptop - 6, 743, ptop + 4, GOLD)
    for tx in (362, 388, 692, 718):
        tree(tx, ptop - 4, 11, "#3F5A48")
    for f in range(3):
        for i in range(6):
            wx = 361 + i * 61
            y = ptop + 12 + f * pod
            rect(wx, y, wx + 52, y + (26 if f == 2 else 20), LIGHT if (f + i) % 3 else "#A9B7AC")
    for tx, r in [(300, 30), (785, 34), (60, 34), (1020, 32)]:
        tree(tx, base, r)
    rect(0, base, W, h, "#CDBD9F")
    rect(0, h - 30, W, h - 22, "#5B4630")
    rect(-60, h - 122, 700, h - 34, TERRA, 18)
    rect(-60, h - 62, 700, h - 50, GOLD)
    for i in range(7):
        rect(20 + i * 92, h - 106, 88 + i * 92, h - 72, LIGHT, 6)
    for i in range(9):
        cx = 45 + i * 75
        d.ellipse(((cx - 10) * s, (h - 42) * s, (cx + 10) * s, (h - 22) * s), fill=INK)
    return im.resize((W, h), Image.LANCZOS)


def cover():
    img, d = canvas(TERRA)
    ph = 800
    img.paste(scene(ph), (0, 0))
    topbar(d, 1, TOTAL)
    d.text((80, ph + 60), "화요일 프로젝트 · Grandeur of Epping", font=font("SemiBold", 30), fill=PEACH)
    y = text_block(d, (80, ph + 115), "에핑역 맞은편에\n들어설 새 집", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 22), "Grandeur of Epping, 위치와 집 구성을 같이 볼게요.",
               font("Regular", 36), fill=CREAM)
    d.text((80, H - 80), "일러스트이며 실제 건물 모습과 달라요", font=font("Regular", 24), fill=PEACH)
    save(img, OUT, 1)


def glance():
    img, d = canvas(SAND)
    y = header(d, 2, "Grandeur of Epping은\n어떤 곳이에요?")
    y = text_block(d, (80, y + 20),
                   "Beecroft Road와 Rawson Street 사이에 계획된 Off the plan(완공 전에 먼저 "
                   "계약하는 새집) 프로젝트예요. 아래층에는 카페와 상점, 옥상에는 정원이 계획돼 있어요.",
                   font("Regular", 36), fill=INK)
    top = y + 35
    cells = [("약 120m", "에핑역(메트로·기차)까지"), ("21층", "저층부 상가·오피스 포함"),
             ("122세대", "1·2·3베드룸 중심"), ("2029년", "완공 목표 시기")]
    cw, ch, g = 450, 210, 20
    for i, (a, b) in enumerate(cells):
        x, yy = 80 + (i % 2) * (cw + g), top + (i // 2) * (ch + g)
        hot = i == 0
        d.rounded_rectangle((x, yy, x + cw, yy + ch), radius=28, fill=TERRA if hot else CREAM)
        d.text((x + 36, yy + 48), a, font=font("Bold", 52), fill=CREAM if hot else TERRA)
        d.text((x + 36, yy + 128), b, font=font("Medium", 32), fill=PEACH if hot else INK)
    source_line(d, "출처: DGS Property Groups · apartments.com.au(거리) · 일정은 바뀔 수 있어요")
    footer(d)
    save(img, OUT, 2)


def metro():
    img, d = canvas(SAND)
    y = header(d, 3, "갈아타지 않고\n시티까지 한 번에")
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
    save(img, OUT, 3)


def mix():
    img, d = canvas(SAND)
    y = header(d, 4, "가족이 살 만한 집을\n늘린 구성이에요")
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
    save(img, OUT, 4)


def town():
    img, d = canvas(SAND)
    y = header(d, 5, "에핑 중심가도\n새 그림을 그리고 있어요")
    y = text_block(d, (80, y + 20),
                   "파라마타 시의회가 2025년 10월 에핑 타운센터 마스터플랜(동네의 장기 밑그림)을 "
                   "채택했어요.", font("Regular", 36), fill=INK)
    y = card(d, y + 25, [("Rawson Street를 걷기 좋은 거리로", "카페와 상점, 넓은 보도와 나무"),
                         ("주차장 자리에 타운 스퀘어", "Epping Civic Place, 주차장은 지하로"),
                         ("Boronia Park까지 골목길 연결", "Beecroft Road에서 공원으로")],
             label="마스터플랜에 담긴 내용")
    source_line(d, "출처: City of Parramatta · 장기 계획이라 시기와 내용은 달라질 수 있어요")
    footer(d)
    save(img, OUT, 5)


def prepare():
    img, d = canvas(SAND)
    y = header(d, 6, "입주까지 남은 시간,\n이렇게 써보세요")
    y = text_block(d, (80, y + 20),
                   "완공까지 여유가 있다는 건, 차근차근 준비할 시간이 있다는 뜻이기도 해요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 30, [("우리 가족에게 맞는 방 개수 정하기", "몇 년 뒤 아이 나이와 재택근무까지 생각해서"),
                         ("잔금 때 필요한 돈 미리 계산하기", "잔금 대출, 인지세, 이사 비용"),
                         ("출퇴근 시간에 에핑역 이용해 보기", "평일 아침 메트로를 직접 타보기")],
             label="지금부터 할 수 있는 3가지")
    footer(d)
    save(img, OUT, 6)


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
    for make in (cover, glance, metro, mix, town, prepare, cta):
        make()
