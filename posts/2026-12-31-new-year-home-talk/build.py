"""New Year's Eve people post: four questions about home to talk over with family.
Colors: 사람/일상 = gold + warm cream. Drawn with Pillow, no photos, no prices.

Run from the repo root:  python posts/2026-12-31-new-year-home-talk/build.py
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from carousel import (GOLD, GREEN, INK, MUTED, SAND, TERRA, H, W,  # noqa: E402
                      canvas, font, footer, save, text_block, topbar, wrap)

OUT = Path(__file__).resolve().parent
TOTAL = 7
S = 2
WARM = "#FBF5EA"
GOLD_DEEP = "#8F6E2F"
BROWN = "#2B2112"
LIGHT = "#F6D98A"


def art(img, fn):
    big = img.resize((W * S, H * S))
    fn(ImageDraw.Draw(big))
    img.paste(big.resize((W, H), Image.LANCZOS))


def sc(*v):
    return [x * S for x in v]


def burst(d, cx, cy, r, col, n=16):
    """One firework: tapered rays with dots at the tips."""
    for k in range(n):
        a = 2 * math.pi * k / n
        r1 = r if k % 2 == 0 else r * .7
        c, s = math.cos(a), math.sin(a)
        d.line(sc(cx + c * r * .25, cy + s * r * .25, cx + c * r1 * .86, cy + s * r1 * .86),
               fill=col, width=5 * S)
        x, y, q = cx + c * r1, cy + s * r1, 7 if k % 2 == 0 else 5
        d.ellipse(sc(x - q, y - q, x + q, y + q), fill=col)


def harbour(d, base):
    """Harbour bridge silhouette between small lit homes, standing on y=base."""
    x0, x1 = 250, 830
    deck = base - 62
    top = lambda t: deck - 150 * 4 * t * (1 - t) - 30      # noqa: E731
    low = lambda t: deck - 118 * 4 * t * (1 - t) + 6       # noqa: E731
    n = 20
    up = [(x0 + (x1 - x0) * i / n, top(i / n)) for i in range(n + 1)]
    dn = [(x0 + (x1 - x0) * i / n, low(i / n)) for i in range(n + 1)]
    for pts, w in ((up, 9), (dn, 9)):
        d.line([(x * S, y * S) for x, y in pts], fill=BROWN, width=w * S, joint="curve")
    for i in range(n):
        d.line(sc(*up[i], *dn[i]), fill=BROWN, width=4 * S)
        d.line(sc(*up[i], *dn[i + 1]), fill=BROWN, width=3 * S)
        if 1 < i < n - 1:
            d.line(sc(*dn[i], dn[i][0], deck), fill=BROWN, width=3 * S)
    d.rectangle(sc(0, deck, W, deck + 14), fill=BROWN)
    for x in (x0 - 34, x1):
        d.rectangle(sc(x, deck - 74, x + 34, base), fill=BROWN)
    for x, w, h, wall, roof in ((40, 150, 104, WARM, TERRA), (890, 150, 104, SAND, GREEN)):
        t = base - h
        d.rectangle(sc(x, t, x + w, base), fill=wall)
        d.polygon([(a * S, b * S) for a, b in ((x - 14, t), (x + w / 2, t - 66), (x + w + 14, t))], fill=roof)
        for wx in (x + 20, x + w - 56):
            d.rectangle(sc(wx, t + 22, wx + 36, t + 58), fill=LIGHT)
        d.rectangle(sc(x + w / 2 - 15, base - 44, x + w / 2 + 15, base), fill=roof)


def gold_topbar(d, idx):
    f = font("Medium", 26)
    d.text((80, 70), "@hojae_sweetrealty", font=f, fill=BROWN)
    d.text((W - 80, 70), f"{idx:02d} / {TOTAL:02d}", font=f, fill=BROWN, anchor="ra")


def cover():
    img, _ = canvas(GOLD)

    def fn(d):
        burst(d, 590, 835, 102, WARM, 20)
        burst(d, 215, 850, 88, TERRA)
        burst(d, 870, 775, 98, GREEN)
        d.rectangle(sc(0, 1200, W, H), fill=WARM)
        harbour(d, 1200)
    art(img, fn)
    d = ImageDraw.Draw(img)
    gold_topbar(d, 1)
    d.text((80, 190), "올해의 마지막 밤, 가족과 나눠보세요", font=font("SemiBold", 34), fill=BROWN)
    y = text_block(d, (80, 250), "새해에는\n어떤 집에서\n살고 싶으세요?", font("Bold", 96), fill=BROWN, spacing=1.26)
    text_block(d, (80, y + 14), "집 이야기를 여는 질문 4가지", font("Medium", 42), fill=BROWN)
    footer(d)
    save(img, OUT, 1)


def bubble(d, y, who, text, right=False):
    f = font("Medium", 37)
    lines = wrap(d, text, f, 640)
    w = max(d.textlength(t, font=f) for t in lines) + 80
    h = 56 + len(lines) * 54
    x = W - 80 - w if right else 80
    fill, col = (GOLD, BROWN) if right else (WARM, INK)
    d.text((W - 88 if right else 88, y), who, font=font("SemiBold", 27), fill=GOLD_DEEP,
           anchor="ra" if right else "la")
    y += 44
    d.rounded_rectangle((x, y, x + w, y + h), radius=34, fill=fill)
    tx = x + w - 60 if right else x + 60
    d.polygon([(tx - 18, y + h - 2), (tx + 18, y + h - 2), (tx + (30 if right else -30), y + h + 24)], fill=fill)
    for i, t in enumerate(lines):
        d.text((x + 40, y + 28 + i * 54), t, font=f, fill=col)
    return y + h + 44


def question(idx, n, title, intro, talk, how):
    img, d = canvas(SAND)
    topbar(d, idx, TOTAL)
    d.rounded_rectangle((80, 165, 250, 223), radius=29, fill=GOLD_DEEP)
    d.text((165, 195), f"질문 {n}", font=font("Bold", 30), fill=WARM, anchor="mm")
    y = text_block(d, (80, 256), title, font("Bold", 64), fill=BROWN, spacing=1.3)
    y = text_block(d, (80, y + 18), intro, font("Regular", 36), fill=INK) + 34
    for i, (who, t) in enumerate(talk):
        y = bubble(d, y, who, t, right=i % 2 == 1)
    f = font("Medium", 35)
    h = 110 + len(wrap(d, how, f, W - 240)) * 51
    top = H - 135 - h
    assert top >= y - 12, (idx, top, y)
    d.rounded_rectangle((80, top, W - 80, top + h), radius=28, fill=WARM, outline=GOLD, width=3)
    d.text((120, top + 32), "이렇게 정리해 보세요", font=font("Bold", 29), fill=GOLD_DEEP)
    text_block(d, (120, top + 80), how, f, fill=INK, max_w=W - 240)
    footer(d)
    save(img, OUT, idx)


def memo():
    img, d = canvas(SAND)
    topbar(d, 6, TOTAL)
    y = text_block(d, (80, 165), "우리 집 2027 메모", font("Bold", 68), fill=BROWN, spacing=1.3)
    text_block(d, (80, y + 10), "화면을 캡처해서 가족과 함께 채워보세요.", font("Regular", 36), fill=INK)
    top, bot = 370, 1215
    d.rounded_rectangle((80, top, W - 80, bot), radius=28, fill=WARM)
    d.rounded_rectangle((80, top, W - 80, top + 24), radius=12, fill=GOLD)
    f = font("SemiBold", 36)
    rows = ["1. 집을 옮기고 싶은 이유", "2. 매일 편했으면 하는 것", "3. 꼭 필요한 것 3가지", "4. 생각하는 시기"]
    yy = top + 62
    for i, r in enumerate(rows):
        d.text((120, yy), r, font=f, fill=GOLD_DEEP)
        if i == 2:
            for k in range(3):
                x = 120 + k * 285
                d.ellipse((x, yy + 84, x + 34, yy + 118), outline=GOLD, width=3)
                d.line((x + 48, yy + 120, x + 262, yy + 120), fill=GOLD, width=3)
        else:
            d.line((120, yy + 120, W - 120, yy + 120), fill=GOLD, width=3)
        yy += 192
    footer(d)
    save(img, OUT, 6)


def cta():
    img, _ = canvas(GOLD)
    top = H - 490

    def fn(d):
        burst(d, 890, 270, 105, WARM, 20)
        burst(d, 735, 175, 52, TERRA, 12)
        d.rectangle(sc(0, top, W, H), fill=WARM)
        harbour(d, top)
    art(img, fn)
    d = ImageDraw.Draw(img)
    gold_topbar(d, TOTAL)
    y = text_block(d, (80, 165), "새해 복\n많이 받으세요", font("Bold", 84), fill=BROWN, spacing=1.3)
    text_block(d, (80, y + 16), "나눈 이야기를 DM으로 들려주세요.\n다음에 무엇을 보면 좋을지 같이 정리해 드릴게요.",
               font("Regular", 38), fill=BROWN)
    d.text((80, top + 65), "상담 문의", font=font("SemiBold", 34), fill=TERRA)
    yy = top + 130
    for line, col in [("hojae@sweetrealty.com.au", BROWN), ("0435 938 771", BROWN),
                      ("@hojae_sweetrealty", GOLD_DEEP)]:
        d.text((80, yy), line, font=font("Medium", 40), fill=col)
        yy += 60
    d.text((80, H - 95), "Hojae Lee · Sales Consultant | Sweet Realty", font=font("Regular", 28), fill=MUTED)
    save(img, OUT, TOTAL)


def preview():
    sheet = Image.new("RGB", (4 * 560 + 20, 2 * 695 + 20), "white")
    for i in range(TOTAL):
        s = Image.open(OUT / f"{i + 1:02d}.png").resize((540, 675), Image.LANCZOS)
        sheet.paste(s, (20 + i % 4 * 560, 20 + i // 4 * 695))
    sheet.save(OUT / "preview_all.png")


if __name__ == "__main__":
    cover()
    question(2, 1, "왜 집을\n옮기고 싶을까?", "이유를 알면 어떤 집을 볼지 훨씬 선명해져요.",
             [("예를 들면", "아이 방이 하나 있으면 좋겠어"),
              ("이런 대답도", "나는 이사 걱정 없이 오래 살고 싶어")],
             "각자 이유를 하나씩 말하고, 겹치는 이유에 동그라미를 쳐보세요.")
    question(3, 2, "평일 하루가\n어땠으면 좋겠어?", "집은 주말보다 평일에 더 자주 쓰는 공간이에요.",
             [("예를 들면", "출근길이 조금만 짧았으면 좋겠어"),
              ("이런 대답도", "저녁에 같이 산책할 곳이 있으면 해")],
             "아침, 저녁, 주말로 나눠서 가장 바꾸고 싶은 시간을 하나 골라보세요.")
    question(4, 3, "꼭 필요한 것\n3가지만 고른다면?", "모든 조건을 다 갖춘 집은 찾기 어려워요.",
             [("예를 들면", "방 2개, 역 가까운 곳, 주차 자리"),
              ("이런 대답도", "나는 역보다 햇빛 잘 드는 거실!")],
             "3개씩 적고 비교해 보세요. 둘 다 고른 것이 우리 집의 첫 번째 기준이에요.")
    question(5, 4, "언제쯤이면\n편안할까?", "남들의 속도보다 우리 가족의 일정이 먼저예요.",
             [("예를 들면", "지금 렌트 계약이 끝나는 때에 맞추자"),
              ("이런 대답도", "새해엔 저축하고 그다음에 보자")],
             "날짜를 못 박지 않아도 괜찮아요. ‘새해 상반기’나 ‘2028년쯤’ 정도면 충분해요.")
    memo()
    cta()
    preview()
