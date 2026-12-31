"""Short tip (정보): four things to read in a NSW strata report before buying a unit.

Run from the repo root:  python posts/2027-01-01-strata-report/build.py
Source: NSW Government 'Buying a strata property' and 'Your strata levies,
finances and insurance' pages, re-checked 2027-01-01. No prices are used.
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (CREAM, GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar)

OUT = Path(__file__).resolve().parent
TOTAL = 6
SOURCE = "출처: NSW Government (nsw.gov.au), 2026년 12월 기준"


def header(d, idx, num, tag, title, body):
    """Tag pill, title and intro text; returns the y below the intro."""
    topbar(d, idx, TOTAL)
    label = f"{num}  {tag}"
    w = d.textlength(label, font=font("Bold", 28)) + 64
    d.rounded_rectangle((80, 170, 80 + w, 228), radius=29, fill=GREEN)
    d.text((80 + w / 2, 183), label, font=font("Bold", 28), fill=CREAM, anchor="ma")
    y = text_block(d, (80, 270), title, font("Bold", 62), fill=GREEN, spacing=1.3)
    return text_block(d, (80, y + 26), body, font("Regular", 36), fill=INK)


def finish(img, d, idx):
    d.text((80, H - 150), SOURCE, font=font("Regular", 24), fill=MUTED)
    footer(d)
    save(img, OUT, idx)


def callout(d, top, text):
    d.rounded_rectangle((80, top, W - 80, top + 190), radius=28, fill=GREEN)
    text_block(d, (120, top + 42), text, font("Medium", 35), fill=SAND, max_w=W - 240)


def checklist(d, top, label, rows):
    h = 120 + len(rows) * 72
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=CREAM)
    d.text((120, top + 40), label, font=font("SemiBold", 30), fill=TERRA)
    y = top + 104
    for row in rows:
        d.rounded_rectangle((120, y + 5, 156, y + 41), radius=8, outline=TERRA, width=4)
        d.line((128, y + 23, 136, y + 32, 149, y + 14), fill=TERRA, width=4, joint="curve")
        d.text((180, y), row, font=font("SemiBold", 36), fill=INK)
        y += 72
    return top + h


def cover():
    img, d = canvas(GREEN)
    topbar(d, 1, TOTAL, dark=True)
    d.text((80, 300), "금요일 짧은 팁 · 아파트 편", font=font("SemiBold", 30), fill=GOLD)
    y = text_block(d, (80, 360), "아파트 살 때,\n건물 통장도\n보셨나요?", font("Bold", 96),
                   fill=SAND, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=TERRA)
    text_block(d, (80, y + 80), "스트라타 리포트(Strata report),\n이 4가지만 먼저 보세요.",
               font("Regular", 40), fill=SAND)
    # apartment block, bottom right
    base = H - 150
    for x, w, floors in ((640, 150, 4), (800, 200, 6)):
        top = base - floors * 62 - 24
        d.rectangle((x, top, x + w, base), fill="#24392E")
        cols = w // 50
        pad = (w - cols * 50) / 2
        for r in range(floors):
            for c in range(cols):
                wx, wy = x + pad + c * 50 + 11, top + 24 + r * 62
                lit = (r * 2 + c * 3 + floors) % 5 == 0
                d.rectangle((wx, wy, wx + 28, wy + 36), fill=GOLD if lit else "#3A5144")
    d.line((600, base, W - 40, base), fill="#3A5144", width=4)
    footer(d, dark=True)
    save(img, OUT, 1)


def funds():
    img, d = canvas()
    y = header(d, 2, "1", "건물 통장", "건물 통장은\n두 개예요",
               "아파트 소유주들은 관리비(Strata levy)를 함께 모아요. "
               "그 돈은 쓰임에 따라 두 통장으로 나뉘어요.")
    top, cw = y + 40, (W - 160 - 30) // 2
    for i, (ko, en, use, color) in enumerate([
            ("일상 관리", "Administrative fund", "청소·공과금·보험 등\n매일의 운영비", GREEN),
            ("큰 공사", "Capital works fund", "외벽 도색, 공용 설비\n교체 같은 큰 비용", TERRA)]):
        x = 80 + i * (cw + 30)
        d.rounded_rectangle((x, top, x + cw, top + 310), radius=28, fill=CREAM)
        d.rounded_rectangle((x + 36, top + 38, x + 92, top + 46), radius=4, fill=color)
        d.text((x + 36, top + 66), ko, font=font("Bold", 46), fill=color)
        d.text((x + 36, top + 134), en, font=font("Medium", 28), fill=MUTED)
        text_block(d, (x + 36, top + 194), use, font("Medium", 32), fill=INK, max_w=cw - 60)
    callout(d, top + 345, "리포트에서 두 통장의 잔액을 보고, 밀린 관리비는 관리비 증명서(Section 184)로 확인하세요.")
    d.text((80, H - 188), "* 건물이 따로 떨어진 2세대 단지는 큰 공사 통장이 없을 수도 있어요.",
           font=font("Regular", 24), fill=MUTED)
    finish(img, d, 2)


def works():
    img, d = canvas()
    y = header(d, 3, "2", "공사 계획", "앞으로 10년,\n어떤 공사가 있을까요?",
               "10년 공사 계획(10-year capital works plan)을 "
               "큰 공사 통장의 잔액과 나란히 놓고 보세요.")
    y = checklist(d, y + 40, "함께 확인해요", ["예정된 큰 공사가 있는지", "알려진 하자와 수리 진행 상황",
                                          "공사비를 어떻게 마련할 계획인지"])
    callout(d, y + 35, "관리비가 낮다고 늘 좋은 건 아니에요. 모아둔 돈이 부족하면 나중에 특별 분담금(Special levy)이 생길 수 있어요.")
    finish(img, d, 3)


def minutes():
    img, d = canvas()
    y = header(d, 4, "3", "회의록", "회의록에는\n건물의 일상이 보여요",
               "소유주 회의록(Meeting minutes)을 읽으면 건물이 평소 어떻게 관리되는지 알 수 있어요.")
    y = checklist(d, y + 40, "이런 내용을 찾아보세요", ["같은 문제가 반복해서 나오는지", "주민 간 분쟁이나 법적 문제",
                                               "건물 보험을 언제 점검했는지"])
    callout(d, y + 35, "문제가 있었다는 사실만큼, 어떻게 해결해 왔는지도 중요해요. 해결 과정까지 함께 읽어보세요.")
    finish(img, d, 4)


def bylaws():
    img, d = canvas()
    y = header(d, 5, "4", "생활 규칙", "우리 가족 생활과\n잘 맞나요?",
               "By-laws는 그 건물에서 지켜야 하는 생활 규칙이에요. 계약서에 첨부되니 사인하기 전에 꼭 읽어보세요.")
    y = checklist(d, y + 40, "우리 집 기준으로 체크", ["반려동물", "주차", "내부 공사·변경 승인", "아이들이 놀 수 있는 공간"])
    text_block(d, (80, y + 36), "리포트는 전문 조사 업체에 맡기거나, 매도인 동의를 받아 "
               "관리 회사에서 직접 열람할 수 있어요. (비용 발생)", font("Medium", 32), fill=MUTED)
    finish(img, d, 5)


def cta():
    img, d = canvas(GREEN)
    topbar(d, TOTAL, TOTAL, dark=True)
    y = text_block(d, (80, 330), "리포트, 어디부터\n볼지 막막하다면", font("Bold", 84),
                   fill=SAND, spacing=1.3)
    text_block(d, (80, y + 30), "DM 주세요. 4가지 순서대로\n같이 짚어 드릴게요.",
               font("Regular", 40), fill=SAND)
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


def preview():
    sheet = Image.new("RGB", (3 * 540 + 40, 2 * 675 + 30), "white")
    for i in range(TOTAL):
        s = Image.open(OUT / f"{i + 1:02d}.png").resize((540, 675))
        sheet.paste(s, (10 + i % 3 * 550, 10 + i // 3 * 685))
    sheet.save(OUT / "preview_all.png")


if __name__ == "__main__":
    for slide in (cover, funds, works, minutes, bylaws, cta, preview):
        slide()
