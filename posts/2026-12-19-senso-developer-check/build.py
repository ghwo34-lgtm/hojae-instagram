"""Project post (프로젝트): SENSO, Epping — checking who builds an off-the-plan project.

Run from the repo root:  python posts/2026-12-19-senso-developer-check/build.py
Photos: developer renders cropped from Andy's SENSO deck (knowledge/Senso PDF.pdf),
text-free areas only. Project facts (DASCO 4.5-Star iCIRT, 10-year defect insurance,
location, mix, amenities) come from that deck; no prices on purpose.
Rules: nsw.gov.au Building Commission 'iCIRT' page, 'Strata Building Bond and
Inspections Scheme', 'Ten year defect insurance for apartment buildings';
Home Building Act 1989 s18E (6y major / 2y other). Checked 2026-12-19.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 7
SOURCE = "출처: NSW Building Commission · Home Building Act 1989 (2026년 12월 기준)"


def photo(name, h):
    im = Image.open(OUT / name).convert("RGB")
    s = max(W / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + W, y + h))


def top_scrim(img, h=170, strength=150):
    over = Image.new("L", (1, h))
    for i in range(h):
        over.putpixel((0, i), int(strength * (1 - i / h) ** 1.2))
    img.paste(Image.new("RGB", (W, h), "#000000"), (0, 0), over.resize((W, h)))


def header(d, idx, title, tag="프로젝트 · SENSO"):
    topbar(d, idx, TOTAL)
    f = font("Bold", 28)
    w = d.textlength(tag, font=f) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=TERRA)
    d.text((80 + w / 2, 183), tag, font=f, fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def card(d, top, rows, label=None, accent=TERRA):
    """rows: (main, sub) — sub drawn smaller under main."""
    y = top + 40
    hgt = 40 + (66 if label else 0)
    for main, sub in rows:
        hgt += 62 + (48 if sub else 0) + 18
    hgt += 22
    d.rounded_rectangle((80, top, W - 80, top + hgt), radius=28, fill=CREAM)
    if label:
        d.text((120, y), label, font=font("SemiBold", 30), fill=accent)
        y += 66
    for main, sub in rows:
        d.ellipse((122, y + 16, 134, y + 28), fill=accent)
        d.text((156, y), main, font=font("SemiBold", 36), fill=INK)
        y += 62
        if sub:
            d.text((156, y - 8), sub, font=font("Regular", 30), fill=MUTED)
            y += 48
        y += 18
    return top + hgt


def senso_box(d, top, text):
    f = font("Medium", 33)
    lines = wrap(d, text, f, W - 280)
    hgt = 100 + len(lines) * int(33 * 1.45)
    d.rounded_rectangle((80, top, W - 80, top + hgt), radius=28, fill=TERRA)
    d.text((120, top + 34), "SENSO는?", font=font("Bold", 30), fill="#F6D9B8")
    text_block(d, (120, top + 84), text, f, fill=CREAM, max_w=W - 280)
    return top + hgt


def source_line(d):
    d.text((80, H - 150), SOURCE, font=font("Regular", 24), fill=MUTED)


def cover():
    img, _ = canvas(SAND)
    ph = 800
    img.paste(photo("photo_pool.jpg", ph), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 1, TOTAL, dark=True)
    d.rectangle((0, ph, W, H), fill=TERRA)
    d.text((80, ph + 60), "토요일 프로젝트 · Epping SENSO", font=font("SemiBold", 30), fill="#F6D9B8")
    y = text_block(d, (80, ph + 115), "분양 아파트,\n사진보다 먼저 볼 것", font("Bold", 80),
                   fill=CREAM, spacing=1.25)
    text_block(d, (80, y + 22), "'누가 짓는지' 확인하는 3가지, SENSO로 같이 볼게요.",
               font("Regular", 36), fill=CREAM)
    save(img, OUT, 1)


def why():
    img, d = canvas(SAND)
    y = header(d, 2, "분양은 아직 없는 건물을\n먼저 계약하는 거예요")
    y = text_block(d, (80, y + 30),
                   "렌더 사진은 완공 후의 '목표'예요. 실제 품질은 짓는 회사의 실력과 "
                   "책임감에 달려 있어요. 그래서 계약 전에 이 세 가지를 꼭 확인해요.",
                   font("Regular", 36), fill=INK)
    card(d, y + 50, [("① 개발사·시공사의 iCIRT 별점", "정부가 소개하는 건설사 평가"),
                     ("② 계약서 속 '법인명'과 평가 날짜", "광고 이름과 다를 수 있어요"),
                     ("③ 입주 후 하자, 누가 고쳐주나", "법정 보증 + 본드 또는 10년 보험")],
         label="체크리스트 3")
    footer(d)
    save(img, OUT, 2)


def icirt():
    img, d = canvas(SAND)
    y = header(d, 3, "① iCIRT 별점,\n3개 이상인가요?")
    y = text_block(d, (80, y + 30),
                   "iCIRT는 NSW 건설위원회(Building Commission)가 소개하는 건설사 "
                   "평가 도구예요. 신용평가사 Equifax가 0~5개 별로 매겨요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 45, [("실력·이력·재무 등 6개 항목 평가", None),
                         ("별 3개 이상만 공개 명단에 올라요", None),
                         ("평가는 12개월마다 갱신돼요", None)])
    senso_box(d, y + 40, "개발사 DASCO Australia · iCIRT 4.5-Star\n(개발사 자료 기준)")
    source_line(d)
    footer(d)
    save(img, OUT, 3)


def entity():
    img, d = canvas(SAND)
    y = header(d, 4, "② 브랜드 이름 말고,\n계약서의 법인명으로")
    y = text_block(d, (80, y + 30),
                   "광고 속 이름과 실제로 계약하는 회사(법인)는 다를 수 있어요. "
                   "계약서에 적힌 이름 그대로 검색해야 정확해요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 45, [("계약서에서 Vendor·Builder 법인명 찾기", "ABN = 호주 사업자등록번호도 함께"),
                         ("icirt.com 레지스트리에서 검색", "이름·역할·평가 날짜가 나와요"),
                         ("평가 날짜가 12개월 안인지 확인", "오래된 인증서만 보여주면 다시 확인")],
             label="3단계 확인법")
    text_block(d, (80, y + 45), "모르겠으면 계약 검토 때 변호사·컨베이언서에게 같이 물어보세요.",
               font("SemiBold", 34), fill=TERRA)
    footer(d)
    save(img, OUT, 4)


def defects():
    img, d = canvas(SAND)
    y = header(d, 5, "③ 입주 후 하자,\n누가 고쳐주나요?")
    y = card(d, y + 40, [("법정 보증: 주요 하자 6년 · 그 외 2년", "Home Building Act에 따른 보증"),
                         ("공용부분: 2% 본드 또는 10년 보험", "건축비 2% 예치 or 결함보험(DLI)"),
                         ("둘 중 하나 없으면 입주 허가 X", "입주 허가 = Occupation Certificate")],
             label="NSW 신규 아파트(3세대 이상)")
    senso_box(d, y + 40, "10년 구조 하자 보험(LDI) 적용\n(개발사 자료 기준)")
    source_line(d)
    footer(d)
    save(img, OUT, 5)


def overview():
    img, _ = canvas(SAND)
    ph = 650
    img.paste(photo("photo_garden.jpg", ph), (0, 0))
    top_scrim(img)
    d = ImageDraw.Draw(img)
    topbar(d, 6, TOTAL, dark=True)
    d.text((80, ph + 55), "SENSO · Epping 한눈에", font=font("Bold", 54), fill=GREEN)
    y = ph + 145
    rows = [("위치", "에핑 메트로·기차역 도보권"),
            ("구성", "1·2·3·4베드룸 & 펜트하우스"),
            ("커뮤니티", "루프탑 수영장·시네마·사우나·웰니스"),
            ("마감", "SMEG 주방가전 기본 제공")]
    for k, v in rows:
        d.text((80, y), k, font=font("SemiBold", 32), fill=TERRA)
        d.text((290, y), v, font=font("Medium", 34), fill=INK)
        y += 72
    d.line((80, y + 10, W - 80, y + 10), fill="#D9CDB8", width=2)
    text_block(d, (80, y + 40), "가격·남은 세대는 계속 바뀌어요. DM 주시면 최신 자료로 보내드릴게요.",
               font("Regular", 32), fill=MUTED)
    save(img, OUT, 6)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "사진 말고,\n회사부터 같이 봐요", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "SENSO 개발사 자료와 iCIRT 확인 방법,\n원하시면 하나씩 같이 짚어 드릴게요.",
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
    why()
    icirt()
    entity()
    defects()
    overview()
    cta()
