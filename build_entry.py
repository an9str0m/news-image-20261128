#!/usr/bin/env python3
"""Render the 'THE WORLD IN A DAY' front page for Saturday 2026-11-28.

The six illustrations under assets/ carry no lettering at all; every
word on the page is set here in Pillow so the reviewed wording reaches
the reader exactly as written. Page plan, top to bottom:

    masthead (paper title + date between navy rules)
    lead story  -- Afghanistan school blast, art on the right
    world grid  -- four briefs in two columns, thumb left of each
    footer strip -- Peru floods, wide art on the left

`python3 build_entry.py` rewrites entry.png next to this file. The
render is a pure function of the assets and the copy below, so repeat
runs produce identical bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(ROOT, "assets")

CANVAS = 1024
EDGE = 34                       # page margin on every side
SPAN = CANVAS - 2 * EDGE        # usable width

PAPER = (247, 242, 231)
NAVY = (29, 41, 72)
BRICK = (176, 54, 38)

SERIF_HEAVY = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_HEAVY = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_PLAIN = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

ART_LEAD = "media-generation-spot-school-0-88c6ccdd-120b-4693-bf61-d7dfa2478ab7.webp"
ART_DRONES = "media-generation-spot-drones-0-2b228cac-45fc-4e7e-9b61-ac752e777fbc.webp"
ART_TAIWAN = "media-generation-spot-taiwan-0-52ed7cde-8b56-4f4d-88f9-4f1aa957ee12.webp"
ART_SHIP = "media-generation-spot-ship-0-eb27b28e-7861-44c5-a895-ce3e1ff26655.webp"
ART_VICTORIA = "media-generation-spot-victoria-0-b7c686fb-aab6-42cd-8064-f2bd56b633be.webp"
ART_PERU = "media-generation-spot-peru-0-615223f7-2287-46c6-b0ed-35fbc8b75f97.webp"

_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def text_width(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap_text(draw, s, fnt, limit):
    """Split s into lines that each fit within limit pixels."""
    lines = []
    pending = ""
    for word in s.split():
        trial = word if not pending else pending + " " + word
        if text_width(draw, trial, fnt) <= limit or not pending:
            pending = trial
        else:
            lines.append(pending)
            pending = word
    if pending:
        lines.append(pending)
    return lines


def shrink_font(draw, s, path, size, limit, floor=14):
    """Step size down from the given start until s fits limit."""
    while size > floor and text_width(draw, s, font(path, size)) > limit:
        size -= 1
    return font(path, size)


def cover_crop(name, box_w, box_h):
    """Load an asset and centre-crop it to exactly box_w x box_h."""
    img = Image.open(os.path.join(ART_DIR, name)).convert("RGB")
    ratio = max(box_w / img.width, box_h / img.height)
    img = img.resize((round(img.width * ratio), round(img.height * ratio)),
                     Image.LANCZOS)
    left = (img.width - box_w) // 2
    upper = (img.height - box_h) // 2
    return img.crop((left, upper, left + box_w, upper + box_h))


class Page:
    """The sheet being composed; self.y is the vertical cursor."""

    def __init__(self):
        self.img = Image.new("RGB", (CANVAS, CANVAS), PAPER)
        self.draw = ImageDraw.Draw(self.img)
        self.y = 26

    def rule(self, height):
        self.draw.rectangle([EDGE, self.y, CANVAS - EDGE, self.y + height],
                            fill=NAVY)
        self.y += height

    def gap(self, amount):
        self.y += amount

    def centred(self, s, fnt, colour):
        w = text_width(self.draw, s, fnt)
        self.draw.text(((CANVAS - w) / 2, self.y), s, font=fnt, fill=colour)
        self.y += fnt.size

    def para(self, x, s, fnt, limit, leading, colour=NAVY):
        """Draw a wrapped paragraph at (x, self.y); return its height."""
        start = self.y
        for line in wrap_text(self.draw, s, fnt, limit):
            self.draw.text((x, self.y), line, font=fnt, fill=colour)
            self.y += leading
        return self.y - start


def masthead(page):
    page.rule(7)
    page.gap(4)
    page.rule(3)
    page.gap(12)
    page.centred("THE WORLD IN A DAY", font(SERIF_HEAVY, 46), NAVY)
    page.gap(4)
    page.centred("SATURDAY, NOVEMBER 28, 2026", font(SANS_HEAVY, 47), BRICK)
    page.gap(12)
    page.rule(3)


def lead_story(page):
    art_w, art_h = 402, 214
    art_x = CANVAS - EDGE - art_w
    text_limit = art_x - EDGE - 26
    top = page.y

    page.draw.text((EDGE, top), "AFGHANISTAN", font=font(SANS_HEAVY, 24),
                   fill=BRICK)
    page.y = top + 36
    for line in ("OFFICIALS: 7 STUDENTS KILLED",
                 "IN BLAST BESIDE AFGHAN SCHOOL"):
        fnt = shrink_font(page.draw, line, SANS_HEAVY, 40, text_limit)
        page.draw.text((EDGE, page.y), line, font=fnt, fill=NAVY)
        page.y += fnt.size + 8
    page.gap(4)
    page.para(EDGE,
              "Officials said more than 90 people were injured when a "
              "mining explosives depot exploded beside a middle school "
              "in Asadabad, Kunar.",
              font(SANS_PLAIN, 21), text_limit, 29)

    page.img.paste(cover_crop(ART_LEAD, art_w, art_h), (art_x, top + 2))
    page.draw = ImageDraw.Draw(page.img)
    page.y = max(page.y, top + art_h) + 16


# Each brief: (art, [(headline line, colour), ...], sub-copy)
BRIEFS = [
    (ART_DRONES,
     [("RUSSIA SAYS IT DOWNED", NAVY),
      ("1,246 UKRAINIAN DRONES", BRICK)],
     "The overnight tally from Russia's defence ministry has not "
     "been independently verified."),
    (ART_TAIWAN,
     [("TAIWAN VOTE: KMT HOLDS", NAVY),
      ("TAIPEI AND NEW TAIPEI", NAVY)],
     "China sent 33 military aircraft and 8 naval vessels near Taiwan."),
    (ART_SHIP,
     [("US SAYS IT DISABLED SHIP", NAVY),
      ("IN GULF OF OMAN", NAVY)],
     "US Central Command says Pacific Archer tried to breach the "
     "US blockade of Iran."),
    (ART_VICTORIA,
     [("AUSTRALIA: LABOR LOSES", NAVY),
      ("VICTORIA AFTER 12 YEARS", NAVY)],
     "The Liberal\u2013National Coalition wins the state election; "
     "Jess Wilson is set to become premier."),
]


def brief_cell(page, x, top, width, brief):
    art_name, headline, sub = brief
    thumb = 168
    page.img.paste(cover_crop(art_name, thumb, 148), (x, top + 4))
    draw = ImageDraw.Draw(page.img)
    tx = x + thumb + 16
    limit = x + width - tx
    ty = top
    for line, colour in headline:
        fnt = shrink_font(draw, line, SANS_HEAVY, 26, limit)
        draw.text((tx, ty), line, font=fnt, fill=colour)
        ty += fnt.size + 5
    ty += 3
    # Guard the row budget: step the sub-copy down until its wrapped
    # block fits the room left under the headline, so a longer brief
    # can never bleed into the row below. Today's copy fits at the
    # starting size, so this only fires on future wording changes.
    room = 172 - (ty - top)
    size = 19
    lines = wrap_text(draw, sub, font(SANS_PLAIN, size), limit)
    while size > 14 and len(lines) * (size + 6) > room:
        size -= 1
        lines = wrap_text(draw, sub, font(SANS_PLAIN, size), limit)
    sub_font = font(SANS_PLAIN, size)
    for line in lines:
        draw.text((tx, ty), line, font=sub_font, fill=NAVY)
        ty += size + 6
    return ty - top


def world_grid(page):
    gutter = 28
    col_w = (SPAN - gutter) // 2
    row_h = 176
    top = page.y
    for idx, brief in enumerate(BRIEFS):
        col = idx % 2
        row = idx // 2
        x = EDGE + col * (col_w + gutter)
        brief_cell(page, x, top + row * (row_h + 22), col_w, brief)
    page.draw = ImageDraw.Draw(page.img)
    page.y = top + 2 * row_h + 22 + 14


def footer_strip(page):
    art_w, art_h = 332, 128
    top = page.y
    page.img.paste(cover_crop(ART_PERU, art_w, art_h), (EDGE, top))
    draw = ImageDraw.Draw(page.img)
    tx = EDGE + art_w + 24
    limit = CANVAS - EDGE - tx
    draw.text((tx, top), "PERU", font=font(SANS_HEAVY, 22), fill=BRICK)
    headline = "FLOODWATERS REACH WAIST HEIGHT IN PERU"
    fnt = shrink_font(draw, headline, SANS_HEAVY, 28, limit)
    draw.text((tx, top + 32), headline, font=fnt, fill=NAVY)
    page.draw = draw
    page.y = top + 32 + fnt.size + 10
    page.para(tx,
              "Peru and neighbouring Ecuador declared states of "
              "emergency amid extreme weather.",
              font(SANS_PLAIN, 20), limit, 27)
    page.y = max(page.y, top + art_h)


def build():
    page = Page()
    masthead(page)
    page.gap(16)
    lead_story(page)
    page.rule(3)
    page.gap(14)
    world_grid(page)
    page.rule(3)
    page.gap(14)
    footer_strip(page)
    assert page.y <= CANVAS - 16, f"page overflows: content ends at {page.y}"
    out = os.path.join(ROOT, "entry.png")
    page.img.save(out, optimize=True)
    print("entry.png:", os.path.getsize(out), "bytes; content ends at y =",
          page.y)


if __name__ == "__main__":
    build()
