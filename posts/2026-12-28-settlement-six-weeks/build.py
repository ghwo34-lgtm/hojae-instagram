"""정보 (집구매 A to Z): from exchange to settlement, the six weeks in between.

Run from the repo root:  python posts/2026-12-28-settlement-six-weeks/build.py
Sources (checked 2026-12-28):
- NSW Government 'Contracts and deposits': settlement usually ~6 weeks after
  exchange; final inspection for same condition as at exchange.
- NSW Government 'Buying property off the plan': copy of the registered plan at
  least 21 days before settlement; completion waits for building + registration.
- Revenue NSW 'Who pays transfer duty and when': earliest of settlement or
  3 months from signing; off the plan owner-occupiers who meet
  all conditions may defer up to 12 months, but never past settlement.
- Law Society of NSW 'Finalising your purchase': adjustments, electronic
  settlement, interest or termination if late. REINSW 'Preparing for settlement': keys.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 8


def header(d, idx, title, tag="집구매 A to Z"):
    topbar(d, idx, TOTAL)
    w = d.textlength(tag, font=font("Bold", 28)) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=GREEN)
    d.text((80 + w / 2, 183), tag, font=font("Bold", 28), fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def source_line(d, names):
    d.text((80, H - 150), f"출처: {names}, 2026년 12월 기준",
           font=font("Regular", 24), fill=MUTED)


def numbered(d, top, items, accent=GREEN):
    y = top
    for i, (title, body) in enumerate(items, 1):
        h = 112 + 48 * len(body.split("\n"))
        d.rounded_rectangle((80, y, W - 80, y + h), radius=26, fill=CREAM)
        d.ellipse((115, y + 32, 175, y + 92), fill=accent)
        d.text((145, y + 62), str(i), font=font("Bold", 32), fill=CREAM, anchor="mm")
        d.text((205, y + 34), title, font=font("Bold", 38), fill=INK)
        text_block(d, (205, y + 90), body, font("Regular", 32), fill=MUTED,
                   max_w=W - 320, spacing=1.45)
        y += h + 24
    return y


def key(d, x, y, col=GOLD, hole=GREEN):
    """House-shaped key, drawn lying on its side; about 420 px wide."""
    d.polygon([(x, y + 75), (x + 85, y), (x + 170, y + 75)], fill=col)
    d.rectangle((x + 20, y + 74, x + 150, y + 170), fill=col)
    d.ellipse((x + 62, y + 82, x + 108, y + 128), fill=hole)
    d.rectangle((x + 150, y + 106, x + 420, y + 134), fill=col)
    d.rectangle((x + 325, y + 134, x + 351, y + 176), fill=col)
    d.rectangle((x + 380, y + 134, x + 406, y + 192), fill=col)


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    key(d, 80, 230)
    d.text((80, 510), "집구매 A to Z · 잔금 편", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 570), "계약하고\n열쇠 받기까지,\n6주 동안 하는 일", font("Bold", 92),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 75), "잔금일(Settlement)까지\n순서대로 따라가 볼게요.",
               font("Regular", 40), fill=SAND)
    footer(d, dark=True)
    save(img, OUT, 1)


def timeline():
    img, d = canvas(SAND)
    y = header(d, 2, "전체 흐름부터\n한눈에 볼게요")
    top = y + 40
    d.rounded_rectangle((80, top, W - 80, top + 640), radius=28, fill=CREAM)
    steps = [
        ("계약 교환 (Exchange)", "양쪽이 서명한 계약서를 교환하고\n계약금(Deposit)을 내요."),
        ("준비 기간 · 보통 약 6주", "대출 서류, 보험, 세금을 차례로 챙겨요."),
        ("최종 점검 (Final inspection)", "집 상태가 계약할 때와 같은지 확인해요."),
        ("잔금일 (Settlement)", "남은 금액을 내고 열쇠를 받아요."),
    ]
    ys = [top + 62, top + 228, top + 364, top + 500]
    d.line((145, ys[0] + 20, 145, ys[-1] + 20), fill=GOLD, width=5)
    for i, ((title, body), yy) in enumerate(zip(steps, ys)):
        last = i == len(steps) - 1
        d.ellipse((123, yy - 2, 167, yy + 42), fill=TERRA if last else GREEN)
        d.text((205, yy - 5), title, font=font("Bold", 38), fill=TERRA if last else INK)
        text_block(d, (205, yy + 49), body, font("Regular", 32), fill=MUTED, spacing=1.4)
    text_block(d, (80, top + 675), "정확한 날짜는 계약서에 적혀 있으니 먼저 확인해 두세요.",
               font("SemiBold", 34), fill=GREEN)
    source_line(d, "NSW Government")
    footer(d)
    save(img, OUT, 2)


def prepare():
    img, d = canvas(SAND)
    y = header(d, 3, "6주 동안\n챙길 일 3가지")
    y = numbered(d, y + 16, [
        ("대출 서류 마무리", "정식 승인이 났는지 다시 확인하고,\n은행 서류에 서명해서 제때 보내요."),
        ("집 보험 알아보기", "보험을 언제부터 시작할지\n은행·컨베이언서와 미리 정해요."),
        ("취득세(Transfer duty) 준비", "잔금일과 계약 후 3개월 중\n더 빠른 날까지 내요."),
    ])
    text_block(d, (80, y - 6), "컨베이언서(Conveyancer) = 집 계약과 명의 이전을 맡는 전문가",
               font("Regular", 28), fill=MUTED)
    source_line(d, "Revenue NSW, NAB")
    footer(d)
    save(img, OUT, 3)


def inspection():
    img, d = canvas(SAND)
    y = header(d, 4, "잔금 전 최종 점검,\n이렇게 보세요")
    y = text_block(d, (80, y + 20), "보통 잔금일 전 일주일 안이나 당일 아침에 해요.",
                   font("Regular", 36), fill=INK)
    rows = [
        "계약할 때와 집 상태가 같은지",
        "계약서에 적힌 설비가 그대로 있는지",
        "오븐·에어컨·온수가 잘 작동하는지",
        "수리하기로 한 곳이 끝났는지",
        "짐과 쓰레기가 모두 치워졌는지",
        "열쇠와 리모컨 개수가 맞는지",
    ]
    top, lh = y + 30, 86
    d.rounded_rectangle((80, top, W - 80, top + len(rows) * lh + 50), radius=28, fill=CREAM)
    yy = top + 42
    for r in rows:
        d.rounded_rectangle((120, yy + 4, 160, yy + 44), radius=9, outline=GREEN, width=3)
        d.line((130, yy + 24, 138, yy + 34), fill=TERRA, width=5)
        d.line((138, yy + 34, 152, yy + 13), fill=TERRA, width=5)
        d.text((190, yy), r, font=font("SemiBold", 36), fill=INK)
        yy += lh
    text_block(d, (80, top + len(rows) * lh + 78),
               "다른 점이 보이면 사진을 찍어 바로 컨베이언서에게 알려주세요.",
               font("SemiBold", 34), fill=TERRA)
    source_line(d, "NSW Government, REINSW, NAB")
    footer(d)
    save(img, OUT, 4)


def balance():
    img, d = canvas(SAND)
    y = header(d, 5, "잔금일에 내는 돈,\n이렇게 계산해요")
    top = y + 20
    rows = [("", "매매가", "계약서에 적힌 금액"),
            ("−", "이미 낸 계약금", "교환할 때 낸 Deposit"),
            ("±", "정산금 (Adjustments)", "카운슬비·수도·스트라타 관리비")]
    lh = 120
    d.rounded_rectangle((80, top, W - 80, top + 3 * lh + 164), radius=28, fill=CREAM)
    yy = top + 28
    for sign, name, note in rows:
        d.text((145, yy + 40), sign, font=font("Bold", 54), fill=TERRA, anchor="mm")
        d.text((205, yy), name, font=font("Bold", 38), fill=INK)
        d.text((205, yy + 52), note, font=font("Regular", 31), fill=MUTED)
        yy += lh
    by = top + 3 * lh + 24
    d.rounded_rectangle((80, by, W - 80, by + 140), radius=28, fill=GREEN)
    d.text((145, by + 70), "=", font=font("Bold", 54), fill=GOLD, anchor="mm")
    d.text((205, by + 70), "잔금일에 판매자에게 낼 금액", font=font("Bold", 40), fill=SAND, anchor="lm")
    y = text_block(d, (80, by + 165),
                   "정산금은 판매자가 미리 낸 관리비 등을 날짜대로 나누는 금액이에요. "
                   "컨베이언서가 계산해서 알려줘요.", font("Regular", 35), fill=INK)
    text_block(d, (80, y + 6), "취득세와 컨베이언서 비용은 별도로 준비하세요.",
               font("SemiBold", 34), fill=TERRA)
    source_line(d, "NSW Government, Law Society of NSW")
    footer(d)
    save(img, OUT, 5)


def the_day():
    img, d = canvas(SAND)
    y = header(d, 6, "드디어 잔금일,\n직접 안 가도 돼요")
    numbered(d, y + 16, [
        ("대부분 온라인으로 진행돼요", "은행과 양쪽 컨베이언서가\n전자 시스템에서 처리해요."),
        ("완료되면 연락이 와요", "컨베이언서가 잔금이 끝났다고\n알려줘요."),
        ("열쇠는 에이전트에게서", "잔금 완료가 확인되면\n에이전트가 열쇠를 전해드려요."),
    ], accent=TERRA)
    text_block(d, (80, H - 212), "날짜를 넘기면 이자나 계약 해지로 이어질 수 있어, 미리 준비해요.",
               font("SemiBold", 33), fill=GREEN)
    source_line(d, "Law Society of NSW, REINSW")
    footer(d)
    save(img, OUT, 6)


def off_the_plan():
    img, d = canvas(SAND)
    y = header(d, 7, "Off the plan은\n일정이 조금 달라요")
    top = y + 16
    d.rounded_rectangle((80, top, W - 80, top + 200), radius=28, fill=GREEN)
    text_block(d, (125, top + 42), "잔금일은 6주 뒤가 아니라,\n건물이 완공되고 등기된 뒤예요.",
               font("Bold", 42), fill=SAND, spacing=1.35)
    numbered(d, top + 224, [
        ("미리 받는 서류가 있어요", "등록된 도면(Registered plan) 사본을\n잔금일 최소 21일 전까지 받아요."),
        ("취득세를 미룰 수도 있어요", "직접 살 집이고 조건이 맞으면 최대 12개월\n더 미뤄요. 완공이 먼저면 잔금일까지 내요."),
    ])
    text_block(d, (80, top + 688), "완공 소식이 들리면 대출 준비도 함께 시작하세요.",
               font("SemiBold", 34), fill=TERRA)
    source_line(d, "NSW Government, Revenue NSW")
    footer(d)
    save(img, OUT, 7)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "열쇠 받는 날까지\n옆에서 챙겨드릴게요", font("Bold", 80),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "지금 어느 단계인지 DM으로 알려주세요.\n다음에 할 일을 같이 정리해 드릴게요.",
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
    for slide in (cover, timeline, prepare, inspection, balance, the_day, off_the_plan, cta):
        slide()
