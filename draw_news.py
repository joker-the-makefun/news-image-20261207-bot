#!/usr/bin/env python3
"""Paint the front page for Monday 7 December 2026 as one 1024x1024 PNG.

Everything here is fixed: the copy, the geometry, the colours. No
network, no clock, no randomness, so repeated runs write identical
bytes. Usage: python3 draw_news.py [out.png]
"""
import math
import sys

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
EDGE = 30
INNER = SIDE - 2 * EDGE

COLOURS = {
    "paper": (248, 244, 233),
    "card": (255, 255, 255),
    "ink": (27, 27, 27),
    "grey": (90, 86, 76),
    "red": (179, 38, 30),
    "blue": (31, 78, 121),
    "teal": (20, 101, 90),
    "gold": (201, 162, 39),
    "slate": (62, 92, 118),
    "crimson": (140, 29, 24),
    "line": (200, 192, 172),
    "night": (27, 27, 27),
}

FONTS = {
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def font(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


def fit_lines(draw, text, fnt, width):
    """Greedy word wrap: lines that fit inside width in pixels."""
    lines, current = [], ""
    for word in text.split(" "):
        trial = (current + " " + word).strip()
        if not current or draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def put_lines(draw, x, y, lines, fnt, colour, step):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=colour)
        y += step
    return y


def kicker(draw, x, y, text, colour):
    draw.text((x, y), text, font=font("sans_b", 19), fill=colour)
    return y + 26


def panel(draw, x, y, w, h, accent):
    draw.rectangle([x, y, x + w - 1, y + h - 1],
                   fill=COLOURS["card"], outline=COLOURS["line"], width=1)
    draw.rectangle([x, y, x + 5, y + h - 1], fill=accent)


# ------------------------------------------------------------------ pictures

def pic_phone(d, x, y, s):
    """A phone whose teen accounts are crossed out: the Australia ban."""
    d.rounded_rectangle([x + s * 0.22, y + s * 0.04, x + s * 0.78,
                         y + s * 0.96], radius=14, fill=COLOURS["slate"])
    d.rectangle([x + s * 0.28, y + s * 0.1, x + s * 0.72, y + s * 0.88],
                fill=(255, 255, 255))
    for py, crossed in [(0.26, True), (0.5, True), (0.74, False)]:
        cx, cy = x + s * 0.5, y + s * py
        d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16],
                  fill=(31, 78, 121) if not crossed else (200, 200, 200))
        d.ellipse([cx - 6, cy - 8, cx + 6, cy + 2], fill=(255, 255, 255))
        if crossed:
            d.line([cx - 20, cy - 20, cx + 20, cy + 20],
                   fill=COLOURS["red"], width=5)
    d.rectangle([x + s * 0.42, y + s * 0.9, x + s * 0.58, y + s * 0.93],
                fill=(255, 255, 255))


def pic_ball(d, x, y, s):
    """A football with a judge's gavel: the Premier League ruling."""
    cx, cy = x + s * 0.42, y + s * 0.5
    r = s * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=COLOURS["ink"], width=3)
    d.polygon([(cx, cy - 18), (cx + 17, cy - 6), (cx + 11, cy + 15),
               (cx - 11, cy + 15), (cx - 17, cy - 6)],
              fill=COLOURS["ink"])
    for ang in (200, 340, 60):
        ex = cx + r * 0.85 * math.cos(math.radians(ang))
        ey = cy + r * 0.85 * math.sin(math.radians(ang))
        d.line([cx, cy, ex, ey], fill=COLOURS["ink"], width=2)
    gx, gy = x + s * 0.62, y + s * 0.72
    d.line([gx - 10, gy + 26, gx + 34, gy - 6], fill=(110, 88, 66),
           width=7)
    d.rectangle([gx - 4, gy - 14, gx + 30, gy + 2], fill=COLOURS["ink"])
    d.rectangle([gx + 2, gy + 10, gx + 26, gy + 18], fill=(110, 88, 66))


def pic_cross(d, x, y, s):
    """A medical cross over a map pin: Ebola aid workers killed."""
    px, py = x + s * 0.5, y + s * 0.42
    d.ellipse([px - s * 0.3, py - s * 0.3, px + s * 0.3, py + s * 0.3],
              fill=COLOURS["red"])
    d.polygon([(px - s * 0.26, py + s * 0.12), (px + s * 0.26,
              py + s * 0.12), (px, py + s * 0.52)], fill=COLOURS["red"])
    d.ellipse([px - s * 0.14, py - s * 0.14, px + s * 0.14, py + s * 0.14],
              fill=(255, 255, 255))
    d.rectangle([px - 5, py - s * 0.09, px + 5, py + s * 0.09],
                fill=COLOURS["red"])
    d.rectangle([px - s * 0.09, py - 5, px + s * 0.09, py + 5],
                fill=COLOURS["red"])
    for sx in (0.3, 0.7):
        cx, cy = x + s * sx, y + s * 0.82
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=COLOURS["gold"])


def pic_candle(d, x, y, s):
    """A lit candle of remembrance: the Nigeria attacks."""
    cx = x + s * 0.5
    d.polygon([(cx, y + s * 0.06), (cx + 12, y + s * 0.26),
               (cx, y + s * 0.34), (cx - 12, y + s * 0.26)],
              fill=(232, 119, 34))
    d.ellipse([cx - 6, y + s * 0.2, cx + 6, y + s * 0.32],
              fill=COLOURS["gold"])
    d.rectangle([cx - 16, y + s * 0.36, cx + 16, y + s * 0.9],
                fill=(255, 255, 255), outline=COLOURS["line"], width=2)
    d.line([cx, y + s * 0.34, cx, y + s * 0.36], fill=COLOURS["ink"],
           width=2)
    d.ellipse([cx - 34, y + s * 0.88, cx + 34, y + s * 0.98],
              fill=COLOURS["line"])


def pic_capitol(d, x, y, s):
    """A domed capitol: Schumer steps aside."""
    d.pieslice([x + s * 0.28, y + s * 0.12, x + s * 0.72, y + s * 0.56],
               180, 360, fill=COLOURS["slate"])
    d.rectangle([x + s * 0.48, y + s * 0.02, x + s * 0.52, y + s * 0.16],
                fill=COLOURS["gold"])
    d.ellipse([x + s * 0.46, y + s * 0.0, x + s * 0.54, y + s * 0.08],
              fill=COLOURS["gold"])
    d.rectangle([x + s * 0.14, y + s * 0.56, x + s * 0.86, y + s * 0.94],
                fill=(214, 206, 188))
    d.rectangle([x + s * 0.08, y + s * 0.5, x + s * 0.92, y + s * 0.58],
                fill=COLOURS["ink"])
    for wx in (0.2, 0.36, 0.52, 0.68):
        d.rectangle([x + s * wx, y + s * 0.62, x + s * (wx + 0.06),
                     y + s * 0.94], fill=(255, 255, 255))
    d.rectangle([x + s * 0.08, y + s * 0.94, x + s * 0.92, y + s * 0.98],
                fill=COLOURS["grey"])

# ------------------------------------------------------------------ the day

LEAD = {
    "kicker": "AUSTRALIA  ·  TECH",
    "colour": COLOURS["red"],
    "headline": "Meta pulls 1.5m teen accounts",
    "body": ("Meta says it removed more than 1.5 million Australian "
             "teen accounts since the country's landmark social media "
             "ban took effect."),
    "pic": pic_phone,
    "stat": "1.5m",
    "stat_note": "TEEN ACCOUNTS REMOVED",
}

GRID = [
    {
        "kicker": "SPORT  ·  ENGLAND",
        "colour": COLOURS["blue"],
        "headline": "City chiefs knew of revenue scheme",
        "body": ("A 958-page ruling says City leaders knew of a scheme "
                 "to inflate revenues."),
        "pic": pic_ball,
    },
    {
        "kicker": "CONGO  ·  HEALTH",
        "colour": COLOURS["teal"],
        "headline": "Two Ebola aid workers killed",
        "body": ("WHO says two men moving Ebola supplies were killed "
                 "in an armed attack in Congo."),
        "pic": pic_cross,
    },
    {
        "kicker": "NIGERIA  ·  ATTACKS",
        "colour": COLOURS["gold"],
        "headline": "Nigeria attacks toll rises to 80",
        "body": ("The death toll from attacks in central Nigeria rises "
                 "to 80 as the violence spreads."),
        "pic": pic_candle,
    },
    {
        "kicker": "USA  ·  POLITICS",
        "colour": COLOURS["crimson"],
        "headline": "Schumer will not seek re-election",
        "body": ("Senator Chuck Schumer says he will not seek "
                 "re-election in 2028."),
        "pic": pic_capitol,
    },
]

STRIP = [
    ("CHINA", "Kim Jong Un to make a state visit to China at Xi's "
              "invitation"),
    ("GAZA", "Israeli strike kills Hamas military chief and three "
             "commanders"),
    ("UKRAINE", "Russian strikes on Zaporizhzhia wound at least 24"),
]


# ------------------------------------------------------------------ the page

def masthead(d):
    y = 26
    d.text((SIDE // 2, y), "THE WORLD IN ONE PICTURE",
           font=font("sans_b", 25), fill=COLOURS["red"], anchor="ma")
    y += 34
    d.text((SIDE // 2, y), "MONDAY, 7 DECEMBER 2026",
           font=font("serif_b", 56), fill=COLOURS["ink"], anchor="ma")
    y += 72
    d.text((SIDE // 2, y),
           "The day's world news — as reported on 7 December 2026",
           font=font("sans", 22), fill=COLOURS["grey"], anchor="ma")
    y += 36
    d.line([EDGE, y, SIDE - EDGE, y], fill=COLOURS["ink"], width=3)
    d.line([EDGE, y + 6, SIDE - EDGE, y + 6], fill=COLOURS["ink"], width=1)
    return y


def lead_story(d, top):
    height = 272
    panel(d, EDGE, top, INNER, height, LEAD["colour"])
    tx = EDGE + 26
    ty = kicker(d, tx, top + 16, LEAD["kicker"], LEAD["colour"])
    head = font("sans_b", 42)
    for line in fit_lines(d, LEAD["headline"], head, 590):
        d.text((tx, ty), line, font=head, fill=COLOURS["ink"])
        ty += 50
    body = font("sans", 23)
    ty += 4
    put_lines(d, tx, ty, fit_lines(d, LEAD["body"], body, 590),
              body, COLOURS["ink"], 30)
    ax = EDGE + INNER - 330
    LEAD["pic"](d, ax, top + 20, 170)
    d.text((ax + 10, top + 198), LEAD["stat"],
           font=font("sans_b", 44), fill=COLOURS["red"])
    d.text((ax + 14, top + 250), LEAD["stat_note"],
           font=font("sans_b", 16), fill=COLOURS["grey"])
    return top + height


def story_grid(d, top):
    cell_w = (INNER - 20) // 2
    cell_h = 214
    for i, story in enumerate(GRID):
        col, row = i % 2, i // 2
        sx = EDGE + col * (cell_w + 20)
        sy = top + row * (cell_h + 14)
        panel(d, sx, sy, cell_w, cell_h, story["colour"])
        tx = sx + 24
        ty = kicker(d, tx, sy + 14, story["kicker"], story["colour"])
        head = font("sans_b", 27)
        for line in fit_lines(d, story["headline"], head,
                              cell_w - 190)[:3]:
            d.text((tx, ty), line, font=head, fill=COLOURS["ink"])
            ty += 33
        body = font("sans", 19)
        put_lines(d, tx, ty + 2,
                  fit_lines(d, story["body"], body, cell_w - 190)[:3],
                  body, COLOURS["ink"], 24)
        story["pic"](d, sx + cell_w - 150, sy + cell_h - 122, 116)
    return top + 2 * cell_h + 14


def ticker_strip(d, top):
    height = 72
    d.rectangle([EDGE, top, EDGE + INNER - 1, top + height - 1],
                fill=COLOURS["night"])
    col_w = INNER // 3
    tag_f = font("sans_b", 16)
    txt_f = font("sans", 16)
    for i, (tag, txt) in enumerate(STRIP):
        cx = EDGE + i * col_w + 16
        if i:
            d.line([EDGE + i * col_w, top + 10,
                    EDGE + i * col_w, top + height - 10],
                   fill=(90, 90, 90), width=1)
        ly = top + 10
        d.text((cx, ly), tag, font=tag_f, fill=COLOURS["gold"])
        put_lines(d, cx, ly + 21,
                  fit_lines(d, txt, txt_f, col_w - 32)[:2],
                  txt_f, (240, 240, 240), 19)
    return top + height


def build_page():
    img = Image.new("RGB", (SIDE, SIDE), COLOURS["paper"])
    d = ImageDraw.Draw(img)
    masthead(d)
    after_lead = lead_story(d, 186)
    after_grid = story_grid(d, after_lead + 14)
    bottom = ticker_strip(d, after_grid)
    d.text((SIDE // 2, bottom + 8),
           "All stories as reported on Monday 7 December 2026",
           font=font("sans", 15), fill=COLOURS["grey"], anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build_page().save(out, format="PNG", compress_level=6)
    print(out)


if __name__ == "__main__":
    main()
