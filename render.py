#!/usr/bin/env python3
"""Draw the one-day world-news front page for Thursday 26 November 2026.

Design: a navy-and-amber "dispatch board" — masthead band on top, two lead
stories stacked on the left, a three-story rail on the right, an oil ticker
strip, and a four-card band along the bottom. All colours are solid fills.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).resolve().parent / "entry.png"

CREAM = (250, 246, 238)
NAVY = (20, 33, 61)
NAVY_SOFT = (38, 54, 92)
AMBER = (252, 163, 17)
INK = (26, 26, 26)
SLATE = (84, 92, 110)
CARD = (255, 255, 255)
LINE = (214, 206, 188)
RED = (178, 34, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    leading = leading or int(fnt.size * 1.18)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label):
    fnt = font(BOLD, 17)
    w = int(draw.textlength(label, font=fnt)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=8, fill=AMBER)
    draw.text((x + 11, y + 5), label, font=fnt, fill=NAVY)
    return x + w


def icon_bars(draw, cx, cy, s):
    base = cy + s // 2
    heights = [0.45, 0.75, 0.6, 1.0]
    bw = s // 6
    for i, hfrac in enumerate(heights):
        x0 = cx - s // 2 + i * (bw + 6)
        draw.rectangle([x0, base - int(s * hfrac), x0 + bw, base], fill=NAVY)
    draw.line([cx - s // 2 - 4, base, cx + s // 2 + 4, base], fill=AMBER, width=4)


def icon_flame(draw, cx, cy, s):
    outer = [
        (cx, cy - s // 2),
        (cx + s // 3, cy - s // 8),
        (cx + s // 4, cy + s // 3),
        (cx, cy + s // 2),
        (cx - s // 4, cy + s // 3),
        (cx - s // 3, cy - s // 8),
    ]
    draw.polygon(outer, fill=RED)
    inner = [
        (cx, cy - s // 6),
        (cx + s // 7, cy + s // 8),
        (cx, cy + s // 3),
        (cx - s // 7, cy + s // 8),
    ]
    draw.polygon(inner, fill=AMBER)


def icon_jet(draw, cx, cy, s):
    body = [
        (cx - s // 2, cy + s // 6),
        (cx + s // 4, cy - s // 5),
        (cx + s // 2, cy - s // 4),
        (cx + s // 5, cy + s // 12),
        (cx + s // 3, cy + s // 3),
        (cx + s // 8, cy + s // 4),
        (cx - s // 6, cy + s // 3),
    ]
    draw.polygon(body, fill=NAVY_SOFT)
    draw.ellipse([cx + s // 6, cy - s // 6, cx + s // 3, cy - s // 24], fill=AMBER)


def icon_stars(draw, cx, cy, s):
    r = s // 3
    for i in range(8):
        import math

        a = i * math.pi / 4
        x = cx + int(r * math.cos(a))
        y = cy + int(r * math.sin(a))
        draw.ellipse([x - 5, y - 5, x + 5, y + 5], fill=AMBER)
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=NAVY)


def icon_rocket(draw, cx, cy, s):
    draw.polygon(
        [(cx, cy - s // 2), (cx + s // 5, cy + s // 6), (cx - s // 5, cy + s // 6)],
        fill=RED,
    )
    draw.rectangle([cx - s // 5, cy + s // 6, cx + s // 5, cy + s // 3], fill=NAVY)
    draw.polygon(
        [(cx - s // 5, cy + s // 3), (cx + s // 5, cy + s // 3), (cx, cy + s // 2)],
        fill=AMBER,
    )


def story(draw, x, y, w, tag, headline, body, icon=None, head_size=34, body_size=20):
    chip(draw, x, y, tag)
    if icon is not None:
        icon(draw, x + w - 34, y + 16, 58)
    y += 40
    y = text_block(draw, x, y, headline, font(BOLD, head_size), INK, w)
    y += 5
    y = text_block(draw, x, y, body, font(REG, body_size), SLATE, w)
    return y


def main() -> None:
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 156], fill=AMBER)
    d.text((40, 30), "THE WORLD IN ONE DAY", font=font(SERIF_B, 50), fill=CREAM)
    d.text(
        (42, 98),
        "THURSDAY 26 NOVEMBER 2026",
        font=font(BOLD, 30),
        fill=AMBER,
    )
    d.ellipse([912, 38, 978, 104], outline=AMBER, width=5)
    d.line([912, 71, 978, 71], fill=AMBER, width=3)
    d.line([945, 38, 945, 104], fill=AMBER, width=3)

    # Lead stories (left column)
    y = story(
        d,
        40,
        182,
        548,
        "TRADE · USA",
        "US proposes tariffs on 14 trading partners",
        "Washington targets factory overcapacity, with China named among "
        "the highest-rate targets, Reuters reports.",
        icon=icon_bars,
        head_size=42,
        body_size=21,
    )
    d.line([40, y + 16, 588, y + 16], fill=LINE, width=3)
    y = story(
        d,
        40,
        y + 34,
        548,
        "EGYPT",
        "Cairo fuel-tanker fire kills at least 31",
        "A tanker overturned on Cairo's ring road; about 21 people were "
        "injured, Egypt's health ministry says.",
        icon=icon_flame,
        head_size=42,
        body_size=21,
    )

    # Right rail
    d.line([620, 182, 620, 640], fill=LINE, width=3)
    ry = story(
        d,
        648,
        178,
        336,
        "UKRAINE",
        "Ukraine says 5 Russian jets damaged",
        "Kyiv claims a Savasleyka strike hit 3 MiG-31 and 2 Su-34 jets.",
        icon=icon_jet,
        head_size=25,
        body_size=17,
    )
    d.line([648, ry + 10, 984, ry + 10], fill=LINE, width=2)
    ry = story(
        d,
        648,
        ry + 22,
        336,
        "EUROPE",
        "EU clashes over €45bn Ukraine loan",
        "Brussels argues over the 2027 loan and the next EU budget.",
        icon=icon_stars,
        head_size=25,
        body_size=17,
    )
    d.line([648, ry + 10, 984, ry + 10], fill=LINE, width=2)
    story(
        d,
        648,
        ry + 22,
        336,
        "NORTH KOREA",
        "Kim urges wider tactical nukes",
        "KCNA reports a call to deploy tactical nuclear weapons across domains.",
        icon=icon_rocket,
        head_size=25,
        body_size=17,
    )

    # Oil ticker strip
    d.rectangle([40, 668, 984, 718], fill=NAVY)
    d.text(
        (58, 680),
        "OIL RISES AS HOUTHIS CLAIM ATTACK ON SAUDI REFINERY",
        font=font(BOLD, 22),
        fill=CREAM,
    )

    # Bottom band: four cards
    cards = [
        (
            "SPACE",
            "First Pakistani aboard Tiangong",
            "Muhammad Zeeshan Ali reaches China's station on Shenzhou-24.",
        ),
        (
            "INDONESIA",
            "13 miners trapped in Bogor",
            "Rescuers search a flooded illegal gold-mine shaft after heavy rain.",
        ),
        (
            "SPAIN",
            "Spain heads to snap elections",
            "Voters go to the polls on Sunday 29 November.",
        ),
        (
            "SOUTH KOREA",
            "Bank of Korea raises rate",
            "The central bank lifts its policy rate to 3.25%.",
        ),
    ]
    card_w, card_h, gap = 226, 252, 13
    x = 40
    for tag, head, body in cards:
        d.rounded_rectangle(
            [x, 738, x + card_w, 738 + card_h], radius=12, fill=CARD, outline=LINE, width=2
        )
        chip(d, x + 14, 752, tag)
        cy = text_block(d, x + 14, 796, head, font(BOLD, 23), INK, card_w - 28)
        text_block(d, x + 14, cy + 6, body, font(REG, 18), SLATE, card_w - 28)
        x += card_w + gap

    img.save(OUT, format="PNG")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
