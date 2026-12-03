#!/usr/bin/env python3
"""Draw a one-page newspaper front page summing up 3 December 2026 world news.

Output: entry.png (1024x1024). Run: python3 draw_frontpage.py
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 44
PAPER = (247, 243, 234)
INK = (18, 18, 18)
GREY = (90, 86, 78)
RULE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, y, x0=MARGIN, x1=W - MARGIN, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)
    return y + width


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    f_mast = font(SERIF_B, 74)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 26), title, font=f_mast, fill=INK)

    f_date = font(SERIF, 26)
    date_line = "Thursday, 3 December 2026"
    tw = d.textlength(date_line, font=f_date)
    d.text(((W - tw) / 2, 118), date_line, font=f_date, fill=INK)

    f_tag = font(SANS, 17)
    tag = "ELEVEN STORIES  \u00b7  ONE PAGE  \u00b7  WORLD NEWS"
    tw = d.textlength(tag, font=f_tag)
    d.text(((W - tw) / 2, 152), tag, font=f_tag, fill=GREY)

    y = 186
    y = hrule(d, y, width=3)
    y = hrule(d, y + 4, width=1)
    y += 14

    # ---- Lead story: Buffett ----
    f_kick = font(SANS_B, 18)
    d.text((MARGIN, y), "OBITUARY", font=f_kick, fill=GREY)
    y += 26

    f_lead_h = font(SERIF_B, 46)
    lead_head = "Warren Buffett, the \u201cOracle of Omaha\u201d, dies at 96"
    lines = wrap(d, lead_head, f_lead_h, W - 2 * MARGIN)
    y = draw_lines(d, lines, MARGIN, y, f_lead_h, leading=54)

    y += 8
    f_lead_b = font(SERIF, 22)
    lead_body = (
        "Berkshire Hathaway said the investor died peacefully in Omaha on "
        "1 December, aged 96. He stepped down as chief executive at the end "
        "of 2025 and as chairman in September 2026, leaving a fortune of "
        "about $160 billion."
    )
    lines = wrap(d, lead_body, f_lead_b, W - 2 * MARGIN)
    y = draw_lines(d, lines, MARGIN, y, f_lead_b, leading=30)

    y += 12
    y = hrule(d, y, width=2)
    y += 14

    # ---- Grid of 6 stories: 2 columns x 3 rows ----
    stories = [
        ("Russian strikes kill at least 17 across Ukraine",
         "Eight killed in Kyiv and six at a Kharkiv bus station; "
         "the German embassy was damaged."),
        ("Iran says more tankers hit mines near Hormuz",
         "Revolutionary Guards report new strikes; Brent crude "
         "touched $96 a barrel."),
        ("Senate passes second Epstein files bill",
         "Unanimous consent on 2 December; lets survivors and states "
         "sue the DOJ over withheld records. Next: President Trump."),
        ("Poland ready to send troops to the Baltic states",
         "Warsaw says it will act without waiting for NATO Article 5; "
         "allies debated intercepting Russian missiles over Ukraine."),
        ("Measles cases in Pennsylvania reach 1,771",
         "Up 64 since the last update, the state health department said."),
        ("Storm floods Gaza tents; 20,000 affected",
         "Heavy rain flooded displacement tents and hospitals across Gaza."),
    ]
    f_grid_h = font(SANS_B, 23)
    f_grid_b = font(SANS, 18)
    col_w = (W - 2 * MARGIN - 28) // 2
    row_h = 132
    for i, (head, body) in enumerate(stories):
        col = i % 2
        row = i // 2
        x = MARGIN + col * (col_w + 28)
        top = y + row * row_h
        if col == 1:
            d.line([(MARGIN + col_w + 14, top), (MARGIN + col_w + 14, top + row_h - 18)],
                   fill=(180, 175, 164), width=1)
        hl = wrap(d, head, f_grid_h, col_w)
        ty = draw_lines(d, hl, x, top, f_grid_h, leading=27)
        bl = wrap(d, body, f_grid_b, col_w)
        draw_lines(d, bl, x, ty + 4, f_grid_b, leading=23)

    y += 3 * row_h
    y += 4
    y = hrule(d, y, width=2)
    y += 10

    # ---- Also today: 4 items in a row ----
    f_strip_h = font(SANS_B, 17)
    d.text((MARGIN, y), "ALSO TODAY", font=f_strip_h, fill=GREY)
    y += 26

    also = [
        "UAE quits the US-led Sudan peace group",
        "Trump: Turkey to drop Russian S-400s to buy F-35 jets",
        "First doses given in an Ebola vaccine trial in DR Congo",
        "Estonia closes Russia border crossings after sabotage",
    ]
    f_also = font(SANS_B, 17)
    col_w2 = (W - 2 * MARGIN - 3 * 20) // 4
    for i, item in enumerate(also):
        x = MARGIN + i * (col_w2 + 20)
        if i > 0:
            d.line([(x - 10, y), (x - 10, y + 66)], fill=(180, 175, 164), width=1)
        lines = wrap(d, item, f_also, col_w2)
        draw_lines(d, lines, x, y, f_also, leading=21)

    y += 68
    y = hrule(d, y, width=1)
    y += 8

    # ---- Sources footer ----
    f_src = font(SANS, 14)
    src = ("Sources: Berkshire Hathaway \u00b7 CNN \u00b7 The Wall Street Journal \u00b7 "
           "AP \u00b7 Reuters \u00b7 USA Today \u00b7 OilPrice \u00b7 Middle East Eye \u00b7 "
           "CBS News \u00b7 Pennsylvania Department of Health")
    lines = wrap(d, src, f_src, W - 2 * MARGIN)
    y = draw_lines(d, lines, MARGIN, y, f_src, fill=GREY, leading=19)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
