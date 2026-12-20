"""정보 (집구매 A to Z): home loan pre-approval (conditional approval).

Run from the repo root:  python posts/2026-12-21-pre-approval/build.py
Source: NSW Government 'Getting conditional home loan approval'
(nsw.gov.au, last modified 28 Oct 2025, checked 2026-12-21):
3-6 month validity, not a guarantee, full approval needs a valuation,
several applications can hurt your credit score.
Document list is a general checklist; lenders differ (said on the slide).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 7
SOURCE = "출처: NSW Government (nsw.gov.au), 2026년 12월 기준"


def header(d, idx, title, tag="집구매 A to Z"):
    topbar(d, idx, TOTAL)
    w = d.textlength(tag, font=font("Bold", 28)) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=GREEN)
    d.text((80 + w / 2, 183), tag, font=font("Bold", 28), fill=CREAM, anchor="ma")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)


def source_line(d):
    d.text((80, H - 150), SOURCE, font=font("Regular", 24), fill=MUTED)


def numbered(d, top, items, accent=GREEN):
    """Cards with a number badge, a bold title and a short line under it."""
    y = top
    for i, (title, body) in enumerate(items, 1):
        lines_h = 52 + 48 * len(body.split("\n"))
        h = lines_h + 60
        d.rounded_rectangle((80, y, W - 80, y + h), radius=26, fill=CREAM)
        d.ellipse((115, y + 32, 175, y + 92), fill=accent)
        d.text((145, y + 44), str(i), font=font("Bold", 32), fill=CREAM, anchor="ma")
        d.text((205, y + 34), title, font=font("Bold", 38), fill=INK)
        text_block(d, (205, y + 90), body, font("Regular", 32), fill=MUTED,
                   max_w=W - 330, spacing=1.45)
        y += h + 24
    return y


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 400), "집구매 A to Z · 대출 편", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 460), "집 보러 가기 전,\n이것부터 챙기세요", font("Bold", 92),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 80), "대출 사전 승인(Pre-approval),\n처음부터 차근차근 정리했어요.",
               font("Regular", 40), fill=SAND)
    footer(d, dark=True)
    save(img, OUT, 1)


def what():
    img, d = canvas(SAND)
    y = header(d, 2, "Pre-approval,\n한 줄로 말하면?")
    top = y + 40
    d.rounded_rectangle((80, top, W - 80, top + 300), radius=28, fill=GREEN)
    text_block(d, (130, top + 60),
               "\u201c이 정도까지는\n빌려드릴 수 있어요\u201d",
               font("Bold", 56), fill=SAND, spacing=1.35)
    d.text((130, top + 225), "집을 고르기 전에 은행이 미리 알려주는 예상 한도",
           font=font("Medium", 30), fill=GOLD)
    y = text_block(d, (80, top + 360),
                   "은행이 소득·지출·부채를 미리 살펴보고 대출 가능 금액을 알려주는 과정이에요. "
                   "'조건부 승인(Conditional approval)'이라고도 불러요.",
                   font("Regular", 36), fill=INK)
    text_block(d, (80, y + 20), "필수는 아니지만, 첫 집이라면 미리 받아두길 권해요.",
               font("SemiBold", 36), fill=TERRA)
    source_line(d)
    footer(d)
    save(img, OUT, 2)


def benefits():
    img, d = canvas(SAND)
    y = header(d, 3, "미리 받아두면\n좋은 점 3가지")
    numbered(d, y + 40, [
        ("내 예산이 분명해져요", "볼 수 있는 집의 가격대가 정해져서\n인스펙션 시간이 훨씬 효율적이에요."),
        ("대출 과정을 미리 연습해요", "어떤 서류가 필요한지 한 번 겪어보면\n본 신청 때 훨씬 수월해요."),
        ("준비된 구매자로 보여요", "판매자·에이전트에게 바로 진행할 수 있는\n구매자라는 신호가 돼요."),
    ])
    source_line(d)
    footer(d)
    save(img, OUT, 3)


def documents():
    img, d = canvas(SAND)
    y = header(d, 4, "이 서류만 있으면\n금방 시작해요")
    rows = [
        ("신분증", "여권, 운전면허증"),
        ("소득 증빙", "최근 급여명세서(Payslip)"),
        ("저축 내역", "은행 거래내역서"),
        ("기존 부채", "대출·신용카드 한도"),
        ("생활비", "월 지출 내역"),
        ("자영업자라면", "세금신고서·NOA"),
    ]
    top = y + 40
    lh = 78
    d.rounded_rectangle((80, top, W - 80, top + len(rows) * lh + 60), radius=28, fill=CREAM)
    yy = top + 36
    for left, right in rows:
        d.rounded_rectangle((120, yy + 6, 152, yy + 38), radius=8, outline=GREEN, width=3)
        d.line((128, yy + 22, 135, yy + 30), fill=TERRA, width=4)
        d.line((135, yy + 30, 147, yy + 12), fill=TERRA, width=4)
        d.text((176, yy), left, font=font("SemiBold", 36), fill=INK)
        d.text((W - 120, yy + 3), right, font=font("Regular", 32), fill=MUTED, anchor="ra")
        yy += lh
    text_block(d, (80, top + len(rows) * lh + 100),
               "※ 일반적인 체크리스트예요. 은행·브로커마다 요청 서류가 조금씩 달라요. "
               "NOA = 국세청(ATO) 소득세 확정 통지서",
               font("Regular", 30), fill=MUTED)
    footer(d)
    save(img, OUT, 4)


def notes():
    img, d = canvas(SAND)
    y = header(d, 5, "받은 다음,\n꼭 알아둘 3가지")
    numbered(d, y + 40, [
        ("유효기간은 보통 3~6개월", "기간이 지나면 서류를 갱신해서\n다시 받으면 돼요."),
        ("최종 승인은 집을 정한 뒤", "매물이 정해지면 감정평가(Valuation)를 거쳐\n정식 승인(Unconditional)을 받아요."),
        ("신청은 한두 곳에 집중", "여러 은행에 한꺼번에 신청하면\n신용점수에 영향을 줄 수 있어요."),
    ], accent=TERRA)
    source_line(d)
    footer(d)
    save(img, OUT, 5)


def off_the_plan():
    img, d = canvas(SAND)
    y = header(d, 6, "Off the plan이라면\n이렇게 활용해요")
    y = text_block(d, (80, y + 30),
                   "Off the plan은 계약부터 완공까지 시간이 넉넉해서, 사전 승인 유효기간보다 "
                   "길어지는 경우가 많아요. 그래서 두 단계로 나눠 준비하면 편해요.",
                   font("Regular", 36), fill=INK)
    top = y + 50
    steps = [("계약할 때", "내 예산과 계약금(Deposit)\n계획을 확인하는 용도"),
             ("완공이 다가올 때", "그때의 소득·금리로\n정식 대출을 진행")]
    bw = (W - 160 - 40) // 2
    for i, (title, body) in enumerate(steps):
        x = 80 + i * (bw + 40)
        d.rounded_rectangle((x, top, x + bw, top + 300), radius=28,
                            fill=GREEN if i == 0 else CREAM)
        tc = SAND if i == 0 else INK
        d.text((x + 40, top + 40), f"STEP {i + 1}", font=font("Bold", 28),
               fill=GOLD if i == 0 else TERRA)
        d.text((x + 40, top + 90), title, font=font("Bold", 40), fill=tc)
        text_block(d, (x + 40, top + 160), body, font("Regular", 31),
                   fill=SAND if i == 0 else MUTED, max_w=bw - 70, spacing=1.45)
    text_block(d, (80, top + 350),
               "완공 시점 감정가는 계약가와 다를 수 있으니, 여유 자금 계획도 함께 세워두면 든든해요.",
               font("SemiBold", 34), fill=TERRA)
    footer(d)
    save(img, OUT, 6)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "첫 단추,\n같이 끼워봐요", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30),
               "내 예산으로 어떤 집을 볼 수 있을지 궁금하시면\nDM 주세요. 순서대로 정리해 드릴게요.",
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
    what()
    benefits()
    documents()
    notes()
    off_the_plan()
    cta()
