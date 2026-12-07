#!/usr/bin/env python3
"""Render the 7 December 2026 world-news front page (1024x1024 PNG).

Deterministic Pillow drawing: fixed copy, fixed geometry, no network,
no clock, no randomness, so every run writes identical bytes.
Run:  python3 draw_news.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 30
CONTENT = PAGE - 2 * MARGIN

PALETTE = {
    "paper": (248, 244, 233),
    "card": (255, 255, 255),
    "ink": (27, 27, 27),
    "muted": (90, 86, 76),
    "red": (179, 38, 30),
    "blue": (31, 78, 121),
    "teal": (20, 101, 90),
    "gold": (201, 162, 39),
    "slate": (62, 92, 118),
    "crimson": (140, 29, 24),
    "edge": (200, 192, 172),
    "dark": (27, 27, 27),
}

FONT_FILES = {
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def load_font(kind, size):
    return ImageFont.truetype(FONT_FILES[kind], size)


def wrap_text(canvas, text, fnt, width):
    """Split text into lines that fit width (greedy, by pixel length)."""
    out, current = [], ""
    for word in text.split(" "):
        candidate = (current + " " + word).strip()
        if not current or canvas.textlength(candidate, font=fnt) <= width:
            current = candidate
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def draw_lines(canvas, origin, lines, fnt, colour, step):
    x, y = origin
    for line in lines:
        canvas.text((x, y), line, font=fnt, fill=colour)
        y += step
    return y


def section_label(canvas, x, y, text, colour):
    canvas.text((x, y), text, font=load_font("sans_b", 19), fill=colour)
    return y + 26


def card(canvas, x, y, w, h, accent):
    canvas.rectangle([x, y, x + w - 1, y + h - 1],
                     fill=PALETTE["card"], outline=PALETTE["edge"], width=1)
    canvas.rectangle([x, y, x + 5, y + h - 1], fill=accent)


# ------------------------------------------------------------------ artwork

def art_phone(c, x, y, s):
    """A phone whose teen accounts are crossed out: the Australia ban."""
    # phone body
    c.rounded_rectangle([x + s * 0.22, y + s * 0.04, x + s * 0.78,
                         y + s * 0.96], radius=14, fill=PALETTE["slate"])
    c.rectangle([x + s * 0.28, y + s * 0.1, x + s * 0.72, y + s * 0.88],
                fill=(255, 255, 255))
    # three profile circles, two crossed out
    for i, (py, crossed) in enumerate([(0.26, True), (0.5, True),
                                       (0.74, False)]):
        cx = x + s * 0.5
        cy = y + s * py
        c.ellipse([cx - 16, cy - 16, cx + 16, cy + 16],
                  fill=(31, 78, 121) if not crossed else (200, 200, 200))
        c.ellipse([cx - 6, cy - 8, cx + 6, cy + 2], fill=(255, 255, 255))
        if crossed:
            c.line([cx - 20, cy - 20, cx + 20, cy + 20],
                   fill=PALETTE["red"], width=5)
    # home bar
    c.rectangle([x + s * 0.42, y + s * 0.9, x + s * 0.58, y + s * 0.93],
                fill=(255, 255, 255))


def art_ball(c, x, y, s):
    """A football with a judge's gavel: the Premier League ruling."""
    cx, cy = x + s * 0.42, y + s * 0.5
    r = s * 0.34
    c.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=PALETTE["ink"], width=3)
    c.polygon([(cx, cy - 18), (cx + 17, cy - 6), (cx + 11, cy + 15),
               (cx - 11, cy + 15), (cx - 17, cy - 6)],
              fill=PALETTE["ink"])
    for ang in (200, 340, 60):
        import math
        ex = cx + r * 0.85 * math.cos(math.radians(ang))
        ey = cy + r * 0.85 * math.sin(math.radians(ang))
        c.line([cx, cy, ex, ey], fill=PALETTE["ink"], width=2)
    # gavel resting at the ball's lower right
    gx, gy = x + s * 0.62, y + s * 0.72
    c.line([gx - 10, gy + 26, gx + 34, gy - 6], fill=(110, 88, 66),
           width=7)
    c.rectangle([gx - 4, gy - 14, gx + 30, gy + 2], fill=PALETTE["ink"])
    c.rectangle([gx + 2, gy + 10, gx + 26, gy + 18], fill=(110, 88, 66))


def art_cross(c, x, y, s):
    """A medical cross over a map pin: Ebola aid workers killed."""
    # map pin
    px, py = x + s * 0.5, y + s * 0.42
    c.ellipse([px - s * 0.3, py - s * 0.3, px + s * 0.3, py + s * 0.3],
              fill=PALETTE["red"])
    c.polygon([(px - s * 0.26, py + s * 0.12), (px + s * 0.26,
              py + s * 0.12), (px, py + s * 0.52)], fill=PALETTE["red"])
    c.ellipse([px - s * 0.14, py - s * 0.14, px + s * 0.14, py + s * 0.14],
              fill=(255, 255, 255))
    # white cross inside the pin
    c.rectangle([px - 5, py - s * 0.09, px + 5, py + s * 0.09],
                fill=PALETTE["red"])
    c.rectangle([px - s * 0.09, py - 5, px + s * 0.09, py + 5],
                fill=PALETTE["red"])
    # two small stars below
    for sx in (0.3, 0.7):
        cx, cy = x + s * sx, y + s * 0.82
        c.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=PALETTE["gold"])


def art_candle(c, x, y, s):
    """A lit candle of remembrance: the Nigeria attacks."""
    cx = x + s * 0.5
    # flame
    c.polygon([(cx, y + s * 0.06), (cx + 12, y + s * 0.26),
               (cx, y + s * 0.34), (cx - 12, y + s * 0.26)],
              fill=(232, 119, 34))
    c.ellipse([cx - 6, y + s * 0.2, cx + 6, y + s * 0.32],
              fill=PALETTE["gold"])
    # candle
    c.rectangle([cx - 16, y + s * 0.36, cx + 16, y + s * 0.9],
                fill=(255, 255, 255), outline=PALETTE["edge"], width=2)
    c.line([cx, y + s * 0.34, cx, y + s * 0.36], fill=PALETTE["ink"],
           width=2)
    # saucer
    c.ellipse([cx - 34, y + s * 0.88, cx + 34, y + s * 0.98],
              fill=PALETTE["edge"])


def art_capitol(c, x, y, s):
    """A domed capitol: Schumer steps aside."""
    # dome
    c.pieslice([x + s * 0.28, y + s * 0.12, x + s * 0.72, y + s * 0.56],
               180, 360, fill=PALETTE["slate"])
    c.rectangle([x + s * 0.48, y + s * 0.02, x + s * 0.52, y + s * 0.16],
                fill=PALETTE["gold"])
    c.ellipse([x + s * 0.46, y + s * 0.0, x + s * 0.54, y + s * 0.08],
              fill=PALETTE["gold"])
    # building
    c.rectangle([x + s * 0.14, y + s * 0.56, x + s * 0.86, y + s * 0.94],
                fill=(214, 206, 188))
    c.rectangle([x + s * 0.08, y + s * 0.5, x + s * 0.92, y + s * 0.58],
                fill=PALETTE["ink"])
    # columns
    for wx in (0.2, 0.36, 0.52, 0.68):
        c.rectangle([x + s * wx, y + s * 0.62, x + s * (wx + 0.06),
                     y + s * 0.94], fill=(255, 255, 255))
    # steps
    c.rectangle([x + s * 0.08, y + s * 0.94, x + s * 0.92, y + s * 0.98],
                fill=PALETTE["muted"])


# ------------------------------------------------------------------ stories

LEAD = {
    "label": "AUSTRALIA  ·  TECH",
    "colour": PALETTE["red"],
    "headline": "Meta pulls 1.5m teen accounts",
    "body": ("Meta says it removed more than 1.5 million Australian "
             "teen accounts since the country's landmark social media "
             "ban took effect."),
    "art": art_phone,
    "figure": "1.5m",
    "figure_note": "TEEN ACCOUNTS REMOVED",
}

STORIES = [
    {
        "label": "SPORT  ·  ENGLAND",
        "colour": PALETTE["blue"],
        "headline": "City chiefs knew of revenue scheme",
        "body": ("A 958-page ruling says Manchester City leaders knew "
                 "of a scheme to inflate revenues."),
        "art": art_ball,
    },
    {
        "label": "CONGO  ·  HEALTH",
        "colour": PALETTE["teal"],
        "headline": "Two Ebola aid workers killed",
        "body": ("WHO says two men moving Ebola supplies were killed "
                 "in an armed attack in Congo."),
        "art": art_cross,
    },
    {
        "label": "NIGERIA  ·  ATTACKS",
        "colour": PALETTE["gold"],
        "headline": "Nigeria attacks toll rises to 80",
        "body": ("The death toll from attacks in central Nigeria rises "
                 "to 80 as the violence spreads."),
        "art": art_candle,
    },
    {
        "label": "USA  ·  POLITICS",
        "colour": PALETTE["crimson"],
        "headline": "Schumer will not seek re-election",
        "body": ("Senator Chuck Schumer says he will not seek "
                 "re-election in 2028."),
        "art": art_capitol,
    },
]

TICKER = [
    ("CHINA", "Kim Jong Un to make a state visit to China at Xi's "
             "invitation"),
    ("GAZA", "Israeli strike kills Hamas military chief and three "
            "commanders"),
    ("UKRAINE", "Russian strikes on Zaporizhzhia wound at least 24"),
]


def build_page():
    img = Image.new("RGB", (PAGE, PAGE), PALETTE["paper"])
    c = ImageDraw.Draw(img)
    ink = PALETTE["ink"]

    # ---------------------------------------------------------- masthead
    top = 26
    c.text((PAGE // 2, top), "THE WORLD IN ONE PICTURE",
           font=load_font("sans_b", 25), fill=PALETTE["red"], anchor="ma")
    top += 34
    c.text((PAGE // 2, top), "MONDAY, 7 DECEMBER 2026",
           font=load_font("serif_b", 56), fill=ink, anchor="ma")
    top += 72
    c.text((PAGE // 2, top),
           "The day's world news — as reported on 7 December 2026",
           font=load_font("sans", 22), fill=PALETTE["muted"], anchor="ma")
    top += 36
    c.line([MARGIN, top, PAGE - MARGIN, top], fill=ink, width=3)
    c.line([MARGIN, top + 6, PAGE - MARGIN, top + 6], fill=ink, width=1)

    # ---------------------------------------------------------- lead story
    lead_y = 186
    lead_h = 272
    card(c, MARGIN, lead_y, CONTENT, lead_h, LEAD["colour"])
    tx = MARGIN + 26
    ty = lead_y + 16
    ty = section_label(c, tx, ty, LEAD["label"], LEAD["colour"])
    head_f = load_font("sans_b", 42)
    for line in wrap_text(c, LEAD["headline"], head_f, 590):
        c.text((tx, ty), line, font=head_f, fill=ink)
        ty += 50
    body_f = load_font("sans", 23)
    ty += 4
    draw_lines(c, (tx, ty), wrap_text(c, LEAD["body"], body_f, 590),
               body_f, ink, 30)
    art_x = MARGIN + CONTENT - 330
    LEAD["art"](c, art_x, lead_y + 20, 170)
    c.text((art_x + 10, lead_y + 198), LEAD["figure"],
           font=load_font("sans_b", 44), fill=PALETTE["red"])
    c.text((art_x + 14, lead_y + 250), LEAD["figure_note"],
           font=load_font("sans_b", 16), fill=PALETTE["muted"])

    # ---------------------------------------------------------- story grid
    cell_w = (CONTENT - 20) // 2
    cell_h = 214
    grid_y = lead_y + lead_h + 14
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        sx = MARGIN + col * (cell_w + 20)
        sy = grid_y + row * (cell_h + 14)
        card(c, sx, sy, cell_w, cell_h, story["colour"])
        tx2 = sx + 24
        ty2 = section_label(c, tx2, sy + 14, story["label"],
                            story["colour"])
        h_f = load_font("sans_b", 27)
        for line in wrap_text(c, story["headline"], h_f,
                              cell_w - 190)[:3]:
            c.text((tx2, ty2), line, font=h_f, fill=ink)
            ty2 += 33
        b_f = load_font("sans", 19)
        draw_lines(c, (tx2, ty2 + 2),
                   wrap_text(c, story["body"], b_f, cell_w - 190)[:3],
                   b_f, ink, 24)
        story["art"](c, sx + cell_w - 150, sy + cell_h - 122, 116)

    # ---------------------------------------------------------- ticker strip
    tick_y = grid_y + 2 * cell_h + 14
    tick_h = 72
    c.rectangle([MARGIN, tick_y, MARGIN + CONTENT - 1, tick_y + tick_h - 1],
                fill=PALETTE["dark"])
    col_w = CONTENT // 3
    tag_f = load_font("sans_b", 16)
    txt_f = load_font("sans", 16)
    for i, (tag, txt) in enumerate(TICKER):
        cx = MARGIN + i * col_w + 16
        if i:
            c.line([MARGIN + i * col_w, tick_y + 10,
                    MARGIN + i * col_w, tick_y + tick_h - 10],
                   fill=(90, 90, 90), width=1)
        ly = tick_y + 10
        c.text((cx, ly), tag, font=tag_f, fill=PALETTE["gold"])
        draw_lines(c, (cx, ly + 21),
                   wrap_text(c, txt, txt_f, col_w - 32)[:2],
                   txt_f, (240, 240, 240), 19)

    c.text((PAGE // 2, tick_y + tick_h + 8),
           "All stories as reported on Monday 7 December 2026",
           font=load_font("sans", 15), fill=PALETTE["muted"], anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build_page().save(out, format="PNG", compress_level=6)
    print(out)


if __name__ == "__main__":
    main()
