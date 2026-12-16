"""Sample post: how this account will run (People category).

Run from the repo root:  python posts/2026-12-16-channel-intro/build.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 5


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 430), "NEW ROUTINE", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 490), "이 계정,\n이렇게 채워갈게요", font("Bold", 92),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 80), "매주 3번, 시드니 집 이야기를\n쉬운 말로 전해드립니다.",
               font("Regular", 40), fill=SAND)
    footer(d, dark=True)
    save(img, OUT, 1)


def category(idx, tag, title, body, examples, accent):
    img, d = canvas(SAND)
    topbar(d, idx, TOTAL)
    d.rounded_rectangle((80, 200, 300, 262), radius=31, fill=accent)
    d.text((190, 214), tag, font=font("Bold", 30), fill=CREAM, anchor="ma")
    y = text_block(d, (80, 320), title, font("Bold", 68), fill=GREEN, spacing=1.3)
    y = text_block(d, (80, y + 30), body, font("Regular", 38), fill=INK)
    # example card
    top = max(y + 50, 820)
    d.rounded_rectangle((80, top, W - 80, top + 330), radius=28, fill=CREAM)
    d.text((120, top + 40), "이런 내용이에요", font=font("SemiBold", 30), fill=accent)
    yy = top + 100
    for ex in examples:
        d.ellipse((122, yy + 14, 134, yy + 26), fill=accent)
        d.text((156, yy), ex, font=font("Medium", 36), fill=INK)
        yy += 64
    footer(d)
    save(img, OUT, idx)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 380), "궁금한 주제가\n있으신가요?", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    y = text_block(d, (80, y + 30), "DM으로 남겨주시면\n다음 게시물에서 다뤄드릴게요.",
                   font("Regular", 40), fill=SAND)
    d.line((80, y + 60, W - 80, y + 60), fill=GOLD, width=2)
    info = ["Sweet Realty West Ryde", "Shop 6/1003 Victoria Rd, West Ryde NSW",
            "(02) 9807 8649"]
    yy = y + 100
    for i, line in enumerate(info):
        d.text((80, yy), line, font=font("SemiBold" if i == 0 else "Regular", 36),
               fill=GOLD if i == 0 else SAND)
        yy += 58
    footer(d, dark=True, text="이호재 (Andy) · Hojae Lee")
    save(img, OUT, TOTAL)


if __name__ == "__main__":
    cover()
    category(2, "정보", "어려운 부동산,\n쉽게 풀어드려요",
             "세금, 계약 절차, 대출, 첫 집 지원 제도까지.\n공식 출처 기준으로 정리합니다.",
             ["인지세(Stamp Duty) 계산법", "계약 전 체크리스트", "숫자로 보는 동네 시세"],
             GREEN)
    category(3, "프로젝트", "새로 짓는 집,\n직접 보고 전해요",
             "시드니 신규 분양 프로젝트의 위치와\n핵심 포인트를 사실 그대로 소개합니다.",
             ["위치와 교통", "평형별 구성", "현장 방문 후기"], TERRA)
    category(4, "사람·일상", "중개사의 하루도\n함께 나눠요",
             "세미나 현장, 고객님 이야기,\n일상에서 찾은 부동산 팁을 전합니다.",
             ["세미나 현장 스케치", "고객 후기", "동네 산책 속 부동산 팁"], GOLD)
    cta()
