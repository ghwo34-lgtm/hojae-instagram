"""People/everyday post: Hojae's 5-step routine at a 15-minute open inspection.
Colors: 사람/일상 = gold + warm cream (post-conventions, 2026-12-17).

Run from the repo root:  python posts/2026-12-17-inspection-routine/build.py
Text-only design (no photos needed). No prices, no project names.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (GOLD, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 8
LABEL = "사람·일상"

# 사람/일상 palette (Andy, 2026-12-17): gold + warm cream on the shared sand base
WARM = "#FBF5EA"       # warm cream cards/panels
GOLD_DEEP = "#8F6E2F"  # gold dark enough for text/badges on light backgrounds
BROWN = "#2B2112"      # warm dark ink for headlines and text on gold


def num_badge(d, cx, cy, n, r=29, fill=GOLD_DEEP, size=32):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill, outline=WARM, width=4)
    d.text((cx, cy + 1), str(n), font=font("Bold", size), fill=WARM, anchor="mm")


def header(d, idx, step, title, minutes=None):
    topbar(d, idx, TOTAL)
    d.rounded_rectangle((80, 170, 290, 228), radius=29, fill=GOLD)
    d.text((185, 183), LABEL, font=font("Bold", 28), fill=BROWN, anchor="ma")
    if step:
        num_badge(d, 340, 199, step)
    if minutes:
        d.text((W - 80, 183), minutes, font=font("SemiBold", 28), fill=GOLD_DEEP, anchor="ra")
    return text_block(d, (80, 270), title, font("Bold", 62), fill=BROWN, spacing=1.3)


def card(d, top, rows, accent=GOLD_DEEP, label=None):
    """rows: list of (left, right) pairs; right may be ''."""
    lh = 66
    h = len(rows) * lh + (110 if label else 70)
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=WARM)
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


def tip(d, top, text):
    """Green 'Andy's tip' box."""
    f = font("Medium", 34)
    n = len(wrap(d, text, f, W - 240))
    h = 110 + n * int(34 * 1.45)
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=GOLD)
    d.text((120, top + 36), "호재's TIP", font=font("Bold", 28), fill=WARM)
    text_block(d, (120, top + 84), text, f, fill=BROWN, max_w=W - 240)
    return top + h


def gold_topbar(d, idx):
    f = font("Medium", 26)
    d.text((80, 70), "@hojae_sweetrealty", font=f, fill=BROWN)
    d.text((W - 80, 70), f"{idx:02d} / {TOTAL:02d}", font=f, fill=BROWN, anchor="ra")


def cover():
    img, d = canvas(GOLD)
    gold_topbar(d, 1)
    d.text((80, 380), "중개사의 인스펙션 루틴", font=font("SemiBold", 30), fill=WARM)
    y = text_block(d, (80, 440), "오픈하우스 15분,\n저는 이 순서로\n봅니다", font("Bold", 92),
                   fill=BROWN, spacing=1.3)
    d.rectangle((80, y + 30, 200, y + 36), fill=WARM)
    text_block(d, (80, y + 80), "집 보러 가면 뭘 봐야 할지 몰라\n구경만 하고 나오셨다면.",
               font("Regular", 40), fill=BROWN)
    d.text((W // 2, H - 90), "Hojae Lee · Sweet Realty", font=font("Medium", 26), fill=BROWN,
           anchor="ma")
    save(img, OUT, 1)


def why():
    img, d = canvas(SAND)
    y = header(d, 2, None, "짧은 시간,\n순서가 있으면 덜 놓쳐요")
    y = text_block(d, (80, y + 30),
                   "호주에서는 집을 정해진 시간에만 공개하는 경우가 많아요. "
                   "이걸 Open for Inspection(오픈 인스펙션)이라고 해요. "
                   "보통 15~30분이라, 들어가서 둘러보다 보면 금방 끝나요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("밖에서 먼저", "1"), ("물 쓰는 곳", "2"), ("창문과 햇빛", "3"),
                         ("수납과 동선", "4"), ("나오면서 질문", "5")],
             label="제 순서는 이렇습니다")
    footer(d)
    save(img, OUT, 2)


def step_outside():
    img, d = canvas(SAND)
    y = header(d, 3, 1, "들어가기 전,\n밖에서 2분", minutes="~2분")
    y = text_block(d, (80, y + 30),
                   "바로 들어가지 않고 건물 주변부터 봐요. "
                   "공용 공간 상태를 보면 평소 관리가 어떻게 되는지 보이거든요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("외벽·지붕", "금, 얼룩, 물 자국"),
                         ("우편함·쓰레기장", "정리 상태"),
                         ("주차·방문자 주차", "여유 공간"),
                         ("주변 소음", "도로, 상가, 공사")], label="체크 포인트")
    footer(d)
    save(img, OUT, 3)


def step_water():
    img, d = canvas(SAND)
    y = header(d, 4, 2, "물 쓰는 곳은\n꼭 직접 봐요", minutes="~4분")
    y = text_block(d, (80, y + 30),
                   "욕실, 주방, 세탁실(Laundry)은 수리비가 크게 나올 수 있는 곳이에요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("천장·벽 얼룩", "누수 흔적"),
                         ("실리콘·타일 줄눈", "곰팡이, 들뜸"),
                         ("냄새", "환기 상태"),
                         ("수압·배수", "물을 틀어봐도 되는지")], label="체크 포인트")
    tip(d, y + 36, "물을 틀어보기 전엔 현장 에이전트에게 먼저 물어보세요.")
    footer(d)
    save(img, OUT, 4)


def step_light():
    img, d = canvas(SAND)
    y = header(d, 5, 3, "창문을 열고,\n방향을 확인해요", minutes="~3분")
    y = text_block(d, (80, y + 30),
                   "평면도에서 본 향(Aspect, 집이 바라보는 방향)을 현장에서 확인하는 단계예요. "
                   "휴대폰 나침반 앱으로 거실 창이 어디를 보는지 재봐요.",
                   font("Regular", 36), fill=INK)
    y = card(d, y + 50, [("거실 창 방향", "남반구라 북향이 밝음"),
                         ("창을 열었을 때 소리", "닫았을 때와 비교"),
                         ("앞 건물과의 거리", "프라이버시·조망")], label="체크 포인트")
    text_block(d, (80, y + 50), "가능하면 낮 시간 인스펙션에 한 번 더 가보세요.",
               font("SemiBold", 34), fill=GOLD_DEEP)
    footer(d)
    save(img, OUT, 5)


def step_storage():
    img, d = canvas(SAND)
    y = header(d, 6, 4, "문은 열어보고,\n동선은 걸어봐요", minutes="~3분")
    y = text_block(d, (80, y + 30),
                   "사진에서는 안 보이는 부분이에요. 실제로 생활한다고 생각하고 움직여 봐요.",
                   font("Regular", 36), fill=INK)
    card(d, y + 50, [("붙박이장(Built-in) 안쪽", "깊이·선반"),
                     ("세탁기·냉장고 자리", "크기 맞는지"),
                     ("현관 → 주방", "장 본 짐 옮기는 길"),
                     ("침실 사이 거리", "소음, 프라이버시")], label="체크 포인트")
    footer(d)
    save(img, OUT, 6)


def step_questions():
    img, d = canvas(SAND)
    y = header(d, 7, 5, "나오면서\n이 세 가지는 물어봐요", minutes="~3분")
    top = y + 50
    qs = [("(아파트라면) Strata 관리비는 얼마인가요?",
           "Strata Levy: 공용 공간 관리비, 보통 분기마다 내요"),
          ("계약서(Contract)를 받아볼 수 있을까요?",
           "조건을 미리 변호사·컨베이언서와 확인하기 위해"),
          ("판매 방식과 일정은 어떻게 되나요?",
           "경매(Auction)인지, 오퍼를 받는지")]
    for i, (q, a) in enumerate(qs, 1):
        d.rounded_rectangle((80, top, W - 80, top + 170), radius=24, fill=WARM)
        num_badge(d, 140, top + 58, i, r=24, size=26)
        d.text((185, top + 36), q, font=font("SemiBold", 34), fill=INK)
        d.text((185, top + 100), a, font=font("Regular", 28), fill=MUTED)
        top += 195
    footer(d)
    save(img, OUT, 7)


def cta():
    img, d = canvas(GOLD)
    gold_topbar(d, TOTAL)
    y = text_block(d, (80, 330), "다음 인스펙션,\n같이 가실래요?", font("Bold", 84),
                   fill=BROWN, spacing=1.3)
    text_block(d, (80, y + 30),
               "보고 오신 집이 고민되시면 DM 주세요.\n체크한 내용을 같이 정리해 드릴게요.",
               font("Regular", 38), fill=BROWN)
    # Standard contact block (post-conventions) on a warm-cream panel
    top = H - 470
    d.rectangle((0, top - 20, W, H), fill=WARM)
    d.text((80, top + 45), "상담 문의", font=font("SemiBold", 34), fill=TERRA)
    contact = [("hojae@sweetrealty.com.au", BROWN), ("0435 938 771", BROWN),
               ("@hojae_sweetrealty", GOLD_DEEP)]
    yy = top + 110
    for line, col in contact:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty",
           font=font("Regular", 28), fill=MUTED)
    save(img, OUT, TOTAL)


if __name__ == "__main__":
    cover()
    why()
    step_outside()
    step_water()
    step_light()
    step_storage()
    step_questions()
    cta()
