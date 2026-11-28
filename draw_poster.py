#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster (1024x1024 PNG).

Original work for make.fun bounty news-image-20261129.
Draws a newspaper front page: masthead naming the date, six story
panels, each with a short headline, a one-line summary and a simple
pictogram drawn from PIL primitives.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
RED = (176, 42, 48)
NAVY = (31, 56, 100)
TEAL = (14, 107, 107)
GOLD = (176, 132, 32)
GREEN = (46, 111, 64)
GREY = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pictogram(d, kind, x, y, s):
    """Draw a small pictogram inside a square of side s at (x, y)."""
    if kind == "ballot":  # ballot box + tick (Spain)
        d.rectangle([x + s * 0.15, y + s * 0.45, x + s * 0.85, y + s * 0.9],
                    fill=(255, 255, 255), outline=INK, width=3)
        d.rectangle([x + s * 0.32, y + s * 0.28, x + s * 0.68, y + s * 0.48],
                    fill=(255, 255, 255), outline=INK, width=3)
        d.line([x + s * 0.30, y + s * 0.68, x + s * 0.45, y + s * 0.82,
                x + s * 0.72, y + s * 0.52], fill=RED, width=5)
        d.rectangle([x + s * 0.15, y + s * 0.45, x + s * 0.85, y + s * 0.58],
                    fill=(198, 12, 48))
        d.rectangle([x + s * 0.15, y + s * 0.58, x + s * 0.85, y + s * 0.66],
                    fill=(255, 205, 0))
    elif kind == "barrel":  # oil barrel (OPEC+)
        d.rounded_rectangle([x + s * 0.2, y + s * 0.25, x + s * 0.8, y + s * 0.92],
                            radius=8, fill=(40, 40, 48), outline=INK, width=3)
        d.line([x + s * 0.2, y + s * 0.42, x + s * 0.8, y + s * 0.42],
               fill=(255, 255, 255), width=3)
        d.line([x + s * 0.2, y + s * 0.72, x + s * 0.8, y + s * 0.72],
               fill=(255, 255, 255), width=3)
        d.polygon([(x + s * 0.5, y + s * 0.02), (x + s * 0.66, y + s * 0.22),
                   (x + s * 0.5, y + s * 0.30), (x + s * 0.34, y + s * 0.22)],
                  fill=(255, 170, 0), outline=(200, 100, 0))
    elif kind == "cross":  # Swiss cross (Switzerland)
        d.rectangle([x, y, x + s, y + s], fill=(218, 41, 28))
        d.rectangle([x + s * 0.42, y + s * 0.16, x + s * 0.58, y + s * 0.84],
                    fill=(255, 255, 255))
        d.rectangle([x + s * 0.16, y + s * 0.42, x + s * 0.84, y + s * 0.58],
                    fill=(255, 255, 255))
    elif kind == "parliament":  # parliament building (Victoria)
        d.polygon([(x + s * 0.5, y + s * 0.08), (x + s * 0.92, y + s * 0.38),
                   (x + s * 0.08, y + s * 0.38)], fill=(31, 56, 100))
        d.rectangle([x + s * 0.12, y + s * 0.38, x + s * 0.88, y + s * 0.88],
                    fill=(232, 222, 200), outline=INK, width=3)
        for i in range(4):
            cx = x + s * (0.22 + i * 0.19)
            d.rectangle([cx, y + s * 0.46, cx + s * 0.09, y + s * 0.80],
                        fill=(31, 56, 100))
        d.rectangle([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.95],
                    fill=(31, 56, 100))
    elif kind == "rugby":  # rugby ball + posts
        d.line([x + s * 0.18, y + s * 0.10, x + s * 0.18, y + s * 0.92],
               fill=INK, width=4)
        d.line([x + s * 0.82, y + s * 0.10, x + s * 0.82, y + s * 0.92],
               fill=INK, width=4)
        d.line([x + s * 0.18, y + s * 0.55, x + s * 0.82, y + s * 0.55],
               fill=INK, width=4)
        d.ellipse([x + s * 0.30, y + s * 0.30, x + s * 0.70, y + s * 0.85],
                  fill=(150, 60, 30), outline=INK, width=3)
        d.line([x + s * 0.38, y + s * 0.45, x + s * 0.62, y + s * 0.70],
               fill=(255, 255, 255), width=3)
    elif kind == "register":  # clipboard with ticks (South Sudan)
        d.rounded_rectangle([x + s * 0.22, y + s * 0.12, x + s * 0.78, y + s * 0.92],
                            radius=6, fill=(255, 255, 255), outline=INK, width=3)
        d.rounded_rectangle([x + s * 0.38, y + s * 0.06, x + s * 0.62, y + s * 0.20],
                            radius=4, fill=(31, 56, 100))
        for i, yy in enumerate((0.32, 0.52, 0.72)):
            d.line([x + s * 0.32, y + s * (yy + 0.05), x + s * 0.40, y + s * (yy + 0.12),
                    x + s * 0.52, y + s * (yy - 0.02)], fill=GREEN, width=4)
            d.line([x + s * 0.56, y + s * (yy + 0.05), x + s * 0.70, y + s * (yy + 0.05)],
                   fill=(120, 120, 120), width=3)


STORIES = [
    ("EUROPE  ·  POLITICS", "SPAIN VOTES", "ballot", NAVY,
     "Snap election: 38.6m vote as the PP leads — and the far right may enter government for the first time since Franco."),
    ("ENERGY  ·  MARKETS", "OPEC+ SETS 2027 OIL PLAN", "barrel", TEAL,
     "Ministers meet to fix next year's output; targets are expected to stay flat as war clouds supply and Brent sits near $95."),
    ("EUROPE  ·  REFERENDUM", "SWISS VOTE ON FOUR", "cross", RED,
     "Fireworks curbs, a pension tax rise, the marriage tax and looser arms exports — all on one ballot."),
    ("AUSTRALIA", "VICTORIA COUNT GOES ON", "parliament", GREEN,
     "The Coalition's landslide ends 12 years of Labor rule; Wilson is set to be the state's first elected woman premier."),
    ("SPORT", "RUGBY'S NEW CROWN", "rugby", GOLD,
     "France meet South Africa at Twickenham for the first Nations Championship title."),
    ("AFRICA", "SOUTH SUDAN EXTENDS SIGN-UP", "register", NAVY,
     "Voter registration runs to 5 December ahead of the first elections since independence, now set for 11 February 2027."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.text((W // 2, 52), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 118), "SUNDAY  29  NOVEMBER  2026",
           font=font(SANS_B, 34), fill=(255, 205, 0), anchor="mm")
    d.rectangle([0, 168, W, 176], fill=RED)
    d.text((W // 2, 200), "Six stories from around the globe — as reported on 29 November 2026",
           font=font(SERIF, 24), fill=GREY, anchor="mm")

    # --- story grid: 2 columns x 3 rows ---
    margin, gap = 28, 20
    top, bottom = 224, 968
    pw = (W - 2 * margin - gap) // 2
    ph = (bottom - top - 2 * gap) // 3
    f_kick = font(SANS_B, 19)
    f_head = font(SANS_B, 27)
    f_body = font(SANS, 21)

    for i, (kicker, head, pic, color, summary) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (pw + gap)
        y0 = top + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rounded_rectangle([x0, y0, x1, y1], radius=10,
                            fill=(255, 255, 255), outline=(200, 192, 172), width=2)
        d.rounded_rectangle([x0, y0, x1, y0 + 8], radius=4, fill=color)
        # kicker + headline across the full panel width
        d.text((x0 + 18, y0 + 20), kicker, font=f_kick, fill=color)
        hf = f_head
        while d.textlength(head, font=hf) > pw - 36 and hf.size > 20:
            hf = font(SANS_B, hf.size - 1)
        d.text((x0 + 18, y0 + 46), head, font=hf, fill=INK)
        # pictogram at left, summary at right
        ps = 96
        px, py = x0 + 18, y0 + 92
        d.rectangle([px - 6, py - 6, px + ps + 6, py + ps + 6],
                    fill=(247, 242, 231), outline=(210, 202, 182), width=1)
        pictogram(d, pic, px, py, ps)
        tx = px + ps + 22
        tw = x1 - tx - 16
        lines = wrap(d, summary, f_body, tw)
        yy = y0 + 94
        for ln in lines[:5]:
            d.text((tx, yy), ln, font=f_body, fill=(48, 48, 60))
            yy += 26

    # --- footer ---
    d.line([margin, 986, W - margin, 986], fill=(180, 172, 152), width=2)
    d.text((W // 2, 1004),
           "Sources: Reuters · Al Jazeera · swissinfo · ABC News · South Sudan NEC · Planet Rugby",
           font=font(SANS, 18), fill=GREY, anchor="mm")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
