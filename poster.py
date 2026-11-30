#!/usr/bin/env python3
"""Render the news poster for 29 November 2026.

Draws a 1024x1024 newspaper-style poster, "World in a Day - 29 November
2026", from the real news of that day, verified by web research on
30 November 2026 (the day was over everywhere by build time):

  1. Spain: PP 134, Vox 52 win an absolute majority; Sanchez concedes
     after eight years; turnout about 80%, highest in 40 years.
  2. Formula 1, Qatar GP: Antonelli wins, his 10th of the season,
     31.5s clear; Russell 2nd after debris damage; Piastri 3rd.
  3. World Chess Championship, Geneva: Sindarov beats Gukesh in Game 5
     in 47 moves and leads the title match 3-2; first decisive game.
  4. Gulf security: Saudi-led coalition intercepts 3 Houthi missiles;
     Pakistan sends troops to Saudi Arabia.
  5. Los Angeles: magnitude 5.0 earthquake; a Delta jet aborts its
     LAX landing; dozens of aftershocks.
  6. Myanmar: military airstrikes hit a wedding venue and a school;
     dozens of civilians killed.

Deterministic: fixed text, fixed layout, no randomness, no timestamps,
no network. Run: python3 poster.py  (writes entry.png beside itself).
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (14, 27, 46)
NAVY_SOFT = (24, 45, 74)
PAPER = (248, 246, 240)
INK = (18, 35, 58)
MUTED = (58, 74, 94)
AMBER = (245, 179, 1)
WHITE = (255, 255, 255)
DARK = (20, 20, 20)

TITLE = "WORLD IN A DAY"
SUBTITLE = "SUNDAY  \u00b7  29 NOVEMBER 2026"

# (kicker, headline, detail, accent colour, icon kind)
STORIES = [
    (
        "SPAIN  \u00b7  ELECTION",
        "Spain swings right",
        "PP 134, Vox 52 win a majority; S\u00e1nchez concedes. "
        "Turnout ~80%.",
        (192, 57, 43),
        "ballot",
    ),
    (
        "FORMULA 1  \u00b7  QATAR GP",
        "Antonelli wins in Qatar",
        "Antonelli wins by 31.5s; Russell 2nd after debris; "
        "Piastri 3rd.",
        (230, 126, 34),
        "flag",
    ),
    (
        "CHESS  \u00b7  WORLD TITLE",
        "Sindarov strikes first",
        "Beats Gukesh in Game 5 in 47 moves and leads "
        "the title match 3\u20132.",
        (30, 122, 76),
        "board",
    ),
    (
        "MIDDLE EAST  \u00b7  SECURITY",
        "Missiles over the Gulf",
        "3 Houthi missiles intercepted; Pakistan sends "
        "troops to Saudi Arabia.",
        (183, 121, 31),
        "missile",
    ),
    (
        "USA  \u00b7  EARTHQUAKE",
        "Quake rattles Los Angeles",
        "Magnitude 5.0; a Delta jet aborts its LAX "
        "landing; dozens of aftershocks.",
        (14, 124, 123),
        "quake",
    ),
    (
        "MYANMAR  \u00b7  CONFLICT",
        "Airstrikes kill dozens",
        "Military jets hit a wedding venue and a school; "
        "civilians among the dead.",
        (91, 75, 138),
        "blast",
    ),
]

FOOTER = (
    "ALSO ON 29 NOVEMBER  \u2014  Taiwan votes: Taipei mayor re-elected  \u00b7  "
    "US Black Friday online sales hit a record $13.1bn  \u00b7  "
    "United Fidelity Bank seized, the biggest US bank failure since 2024"
)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_ballot(draw, cx, cy, r):
    """A ballot box with a tick."""
    x0, y0 = cx - 17, cy - 12
    x1, y1 = cx + 17, cy + 14
    draw.rounded_rectangle([x0, y0, x1, y1], radius=4,
                           outline=WHITE, width=4)
    draw.line([x0 + 6, y0 - 8, x1 - 6, y0 - 8], fill=WHITE, width=4)
    draw.line(
        [cx - 11, cy - 1, cx - 3, cy + 7, cx + 12, cy - 9],
        fill=AMBER, width=5, joint="curve",
    )


def draw_flag(draw, cx, cy, r):
    """A chequered racing flag on a pole."""
    draw.line([cx - 20, cy - 22, cx - 20, cy + 22], fill=WHITE, width=4)
    sq = 9
    for row in range(3):
        for col in range(4):
            if (row + col) % 2 == 0:
                continue
            x0 = cx - 16 + col * sq
            y0 = cy - 20 + row * sq
            draw.rectangle([x0, y0, x0 + sq, y0 + sq], fill=WHITE)
    draw.rectangle(
        [cx - 16, cy - 20, cx + 20, cy + 7], outline=WHITE, width=3
    )


def draw_board(draw, cx, cy, r):
    """A 4x4 chessboard."""
    sq = 10
    x0, y0 = cx - 2 * sq, cy - 2 * sq
    draw.rectangle([x0, y0, x0 + 4 * sq, y0 + 4 * sq],
                   outline=WHITE, width=3)
    for row in range(4):
        for col in range(4):
            if (row + col) % 2 == 0:
                continue
            draw.rectangle(
                [x0 + col * sq, y0 + row * sq,
                 x0 + (col + 1) * sq, y0 + (row + 1) * sq],
                fill=WHITE,
            )


def draw_missile(draw, cx, cy, r):
    """A missile climbing, with a flame."""
    draw.polygon(
        [(cx, cy - 21), (cx - 8, cy - 4), (cx + 8, cy - 4)], fill=WHITE
    )
    draw.rectangle([cx - 8, cy - 4, cx + 8, cy + 10], fill=WHITE)
    draw.polygon(
        [(cx - 8, cy + 10), (cx - 15, cy + 18), (cx - 8, cy + 14)],
        fill=WHITE,
    )
    draw.polygon(
        [(cx + 8, cy + 10), (cx + 15, cy + 18), (cx + 8, cy + 14)],
        fill=WHITE,
    )
    draw.polygon(
        [(cx - 5, cy + 12), (cx + 5, cy + 12), (cx, cy + 23)],
        fill=AMBER,
    )


def draw_quake(draw, cx, cy, r):
    """A seismograph zigzag."""
    pts = [
        (cx - 21, cy + 2), (cx - 13, cy + 2), (cx - 9, cy - 12),
        (cx - 4, cy + 12), (cx + 1, cy - 16), (cx + 6, cy + 10),
        (cx + 11, cy - 4), (cx + 15, cy + 2), (cx + 21, cy + 2),
    ]
    draw.line(pts, fill=WHITE, width=4, joint="curve")


def draw_blast(draw, cx, cy, r):
    """An eight-point starburst."""
    pts = []
    for i in range(16):
        ang = math.pi * i / 8.0
        rad = 21 if i % 2 == 0 else 9
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=WHITE)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=AMBER)


ICONS = {
    "ballot": draw_ballot,
    "flag": draw_flag,
    "board": draw_board,
    "missile": draw_missile,
    "quake": draw_quake,
    "blast": draw_blast,
}


def draw_panel(draw, x, y, w, h, story):
    kicker, headline, detail, accent, icon = story
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PAPER)
    draw.rounded_rectangle([x, y, x + 10, y + h], radius=5, fill=accent)
    cx, cy = x + 52, y + 50
    draw.ellipse([cx - 29, cy - 29, cx + 29, cy + 29], fill=accent)
    ICONS[icon](draw, cx, cy, 29)

    kick_font = font("DejaVuSans-Bold.ttf", 19)
    draw.text((x + 96, y + 38), kicker, font=kick_font, fill=accent)

    head_font = font("DejaVuSans-Bold.ttf", 33)
    lines = wrap(draw, headline, head_font, w - 48)[:2]
    ly = y + 96
    for line in lines:
        draw.text((x + 24, ly), line, font=head_font, fill=INK)
        ly += 40

    det_font = font("DejaVuSans.ttf", 22)
    lines = wrap(draw, detail, det_font, w - 48)[:2]
    ly = y + 180
    for line in lines:
        draw.text((x + 24, ly), line, font=det_font, fill=MUTED)
        ly += 28


def main():
    img = Image.new("RGB", (SIZE, SIZE), NAVY)
    draw = ImageDraw.Draw(img)

    title_font = font("DejaVuSans-Bold.ttf", 78)
    sub_font = font("DejaVuSans-Bold.ttf", 36)
    tw = draw.textlength(TITLE, font=title_font)
    draw.text(((SIZE - tw) / 2, 22), TITLE, font=title_font, fill=WHITE)
    sw = draw.textlength(SUBTITLE, font=sub_font)
    draw.text(((SIZE - sw) / 2, 106), SUBTITLE, font=sub_font, fill=AMBER)
    draw.line([24, 156, SIZE - 24, 156], fill=AMBER, width=3)

    margin = 24
    gutter = 16
    pw = (SIZE - 2 * margin - gutter) // 2
    ph = 241
    top = 172
    for i, story in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = margin + col * (pw + gutter)
        y = top + row * (ph + gutter)
        draw_panel(draw, x, y, pw, ph, story)

    footer_font = font("DejaVuSans.ttf", 20)
    lines = wrap(draw, FOOTER, footer_font, SIZE - 2 * margin)[:2]
    ly = 936
    for line in lines:
        draw.text((margin, ly), line, font=footer_font, fill=WHITE)
        ly += 27

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    main()
