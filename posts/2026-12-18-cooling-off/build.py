"""Short tip (정보): NSW cooling-off period after exchange.

Run from the repo root:  python posts/2026-12-18-cooling-off/build.py
Source: NSW Government (Fair Trading) 'Contracts and deposits' and
'Buying property off the plan' pages, checked 2026-12-18.
The $1,000,000 figure is an arithmetic example of 0.25%, not a property price.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 6
SOURCE = "출처: NSW Fair Trading (nsw.gov.au), 2026년 12월 기준"


def header(d, idx, title, tag="짧은 팁"):
    topbar(d, idx, TOTAL)
    w = d.textlength(tag, font=font("Bold", 28)) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=GREEN)
    d.text((80 + w / 2, 183), tag, font=font("Bold", 28), fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def card(d, top, rows, accent=TERRA, label=None):
    lh = 66
    h = len(rows) * lh + (110 if label else 70)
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


def source_line(d):
    d.text((80, H - 150), SOURCE, font=font("Regular", 24), fill=MUTED)


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 400), "금요일 짧은 팁 · 계약 편", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 460), "계약하고 나서\n마음이 바뀌었다면?", font("Bold", 92),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 80), "NSW 쿨링오프(Cooling-off),\n5영업일 안에 알아둘 4가지.",
               font("Regular", 40), fill=SAND)
    footer(d, dark=True)
    save(img, OUT, 1)


def timeline():
    img, d = canvas(SAND)
    y = header(d, 2, "계약 교환 후\n5영업일의 '숙려 기간'")
    y = text_block(d, (80, y + 30),
                   "Cooling-off는 계약서를 교환(Exchange)한 뒤에도 계약을 "
                   "해지할 수 있는 기간이에요. 월요일에 교환했다면 다음 주 월요일 오후 5시까지예요.",
                   font("Regular", 36), fill=INK)
    # week strip: exchange Mon -> ends next Mon 5pm
    days = [("월", "교환", "x"), ("화", "1", "b"), ("수", "2", "b"), ("목", "3", "b"),
            ("금", "4", "b"), ("토", "", "w"), ("일", "", "w"), ("월", "5", "e")]
    top = y + 60
    bw, gap = 104, 12
    x0 = (W - (len(days) * bw + (len(days) - 1) * gap)) // 2
    for i, (day, lab, kind) in enumerate(days):
        x = x0 + i * (bw + gap)
        fill = {"x": GREEN, "b": CREAM, "w": "#E2D8C6", "e": TERRA}[kind]
        txt = SAND if kind in "xe" else (MUTED if kind == "w" else INK)
        d.rounded_rectangle((x, top, x + bw, top + 170), radius=20, fill=fill)
        d.text((x + bw / 2, top + 30), day, font=font("SemiBold", 34), fill=txt, anchor="ma")
        d.text((x + bw / 2, top + 95), lab or "–", font=font("Bold", 34 if lab != "교환" else 28),
               fill=txt, anchor="ma")
    d.text((x0 + 7 * (bw + gap) + bw / 2, top + 190), "오후 5시 마감",
           font=font("SemiBold", 26), fill=TERRA, anchor="ma")
    y = top + 260
    card(d, y, [("주말·공휴일은 세지 않아요", ""), ("해지는 반드시 서면(Written notice)으로", "")],
         label="꼭 기억하세요")
    source_line(d)
    footer(d)
    save(img, OUT, 2)


def cost():
    img, d = canvas(SAND)
    y = header(d, 3, "공짜는 아니에요:\n매매가의 0.25%")
    y = text_block(d, (80, y + 30),
                   "쿨링오프 기간에 계약을 해지하면, 매매가의 0.25%를 매도인(Vendor)에게 "
                   "지급해요. 10만 달러당 $250이에요.",
                   font("Regular", 36), fill=INK)
    top = y + 60
    d.rounded_rectangle((80, top, W - 80, top + 300), radius=28, fill=CREAM)
    d.rectangle((80, top, W - 80, top + 10), fill=TERRA)
    d.text((120, top + 50), "계산 예시", font=font("SemiBold", 30), fill=TERRA)
    d.text((120, top + 110), "$1,000,000 × 0.25%", font=font("Medium", 44), fill=INK)
    d.text((W - 120, top + 190), "= $2,500", font=font("Bold", 72), fill=GREEN, anchor="ra")
    text_block(d, (80, top + 360),
               "※ 비율 계산을 보여드리는 예시 금액이에요. 보통 계약금(Deposit)에서 "
               "이 금액을 빼고 나머지를 돌려받아요.",
               font("Regular", 32), fill=MUTED)
    source_line(d)
    footer(d)
    save(img, OUT, 3)


def exceptions():
    img, d = canvas(SAND)
    y = header(d, 4, "쿨링오프가\n없는 경우도 있어요")
    y = card(d, y + 50, [("경매(Auction)로 낙찰받은 경우", ""),
                         ("경매 유찰 후 같은 날 계약한 경우", ""),
                         ("66W 증서로 쿨링오프를 포기한 경우", "")],
             label="이럴 땐 교환 즉시 확정")
    d.rounded_rectangle((80, y + 50, W - 80, y + 260), radius=28, fill=GREEN)
    text_block(d, (120, y + 90),
               "66W 증서(Certificate)는 변호사·컨베이언서가 발급하는 '쿨링오프 포기' 서류예요. "
               "경쟁이 붙은 매물에서 자주 요청받으니, 서명 전에 대출 승인과 건물 점검을 먼저 끝내세요.",
               font("Medium", 33), fill=SAND, max_w=W - 240)
    source_line(d)
    footer(d)
    save(img, OUT, 4)


def off_the_plan():
    img, d = canvas(SAND)
    y = header(d, 5, "분양(Off the plan)은\n10영업일")
    y = text_block(d, (80, y + 30),
                   "완공 전에 계약하는 분양 아파트는 쿨링오프가 기존 주택의 두 배인 "
                   "10영업일이에요. 해지할 때 내는 금액은 똑같이 0.25%예요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("기존 주택", "5영업일"), ("분양(Off the plan)", "10영업일"),
                         ("해지 시 부담", "매매가의 0.25%")], label="한눈에 비교")
    text_block(d, (80, y + 50),
               "이 기간에 계약서에 붙은 공시 자료(Disclosure Statement)와 "
               "완공 기한(Sunset date)을 꼼꼼히 읽어보세요.",
               font("SemiBold", 34), fill=TERRA)
    source_line(d)
    footer(d)
    save(img, OUT, 5)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "교환 전에,\n한 번 더 같이 봐요", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "계약 일정이나 쿨링오프 기한이 헷갈리시면\nDM 주세요. 순서대로 정리해 드릴게요.",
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
    timeline()
    cost()
    exceptions()
    off_the_plan()
    cta()
