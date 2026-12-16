"""Shared helpers for building 1080x1350 carousel slides with Pillow.

Every slide is saved twice: NN.png (archive/preview) and NN.jpg (what gets
published; Instagram accepts JPEG only).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"

# Brand palette
GREEN = "#16281F"      # deep green
SAND = "#EFE6D6"       # sand beige (base)
CREAM = "#F7F2E9"      # lighter sand for cards
TERRA = "#C0643F"      # terracotta
GOLD = "#B8954A"       # gold
INK = "#1E1E1E"
MUTED = "#6B6459"

# Data-insight series palette (kept separate from project posts)
NAVY = "#22314A"
NAVY_MID = "#7186A6"


def font(weight: str = "Regular", size: int = 40) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / f"Pretendard-{weight}.otf"), size)


def canvas(bg: str = SAND) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), bg)
    return img, ImageDraw.Draw(img)


def wrap(draw: ImageDraw.ImageDraw, text: str, f, max_w: int) -> list[str]:
    """Wrap by words (Korean text wraps on spaces); keeps explicit newlines."""
    lines: list[str] = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split(" "):
            test = f"{cur} {word}".strip()
            if draw.textlength(test, font=f) <= max_w or not cur:
                cur = test
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def text_block(draw, xy, text, f, fill=INK, max_w=W - 160, spacing=1.45,
               anchor_center=False) -> int:
    """Draw wrapped text; return the y below the block."""
    x, y = xy
    lh = int(f.size * spacing)
    for line in wrap(draw, text, f, max_w):
        if anchor_center:
            draw.text((W // 2, y), line, font=f, fill=fill, anchor="ma")
        else:
            draw.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def topbar(draw, idx: int, total: int, dark: bool = False,
           handle: str = "@hojae_sweetrealty") -> None:
    col = SAND if dark else MUTED
    f = font("Medium", 26)
    draw.text((80, 70), handle, font=f, fill=col)
    draw.text((W - 80, 70), f"{idx:02d} / {total:02d}", font=f, fill=col, anchor="ra")


def footer(draw, dark: bool = False, text: str = "Hojae Lee · Sweet Realty") -> None:
    col = GOLD if dark else MUTED
    draw.text((W // 2, H - 90), text, font=font("Medium", 26), fill=col, anchor="ma")


def save(img: Image.Image, out_dir: Path, idx: int) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / f"{idx:02d}.png")
    img.convert("RGB").save(out_dir / f"{idx:02d}.jpg", quality=92, subsampling=0)
