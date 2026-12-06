#!/usr/bin/env python3
"""Build-time renderer for the 6 December 2026 news image.

Reads nothing at runtime; the five stories are embedded below and drawn
onto a single 1024x1024 PNG (entry.png) with Pillow. This script is only
run during the build -- the shipped main.py is pure standard library and
never imports Pillow.
"""

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024
OUTPUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (13, 27, 62)
CARD_BG = (255, 255, 255)
PAGE_BG = (238, 240, 244)
TAG_COLOR = (178, 34, 34)
TITLE_COLOR = (16, 16, 16)
SUB_COLOR = (52, 58, 64)
SOURCE_COLOR = (110, 118, 128)

STORIES = [
    {
        "tag": "PAKISTAN",
        "title": "EIGHT HOSTAGES KILLED AT REKO DIQ MINE",
        "subtitle": "Militants attack the Reko Diq copper-gold mine in "
                    "Balochistan; operator Barrick suspends operations.",
        "source": "AP / AFP / Reuters — 6 December 2026",
    },
    {
        "tag": "GAZA",
        "title": "ISRAEL KILLS HAMAS MILITARY CHIEF",
        "subtitle": "Nafez Sbeih killed in an overnight strike on Gaza "
                    "City; six dead in total, including two children.",
        "source": "Reuters / Xinhua — 6 December 2026",
    },
    {
        "tag": "LEBANON",
        "title": "AOUN URGES CALM AFTER HEZBOLLAH PROTESTS",
        "subtitle": "President calls for de-escalation after protests "
                    "injure more than 80 soldiers and security personnel.",
        "source": "Reuters / TRT World — 6 December 2026",
    },
    {
        "tag": "CHINA",
        "title": "COAST GUARD DRIVES OFF JAPANESE BOAT",
        "subtitle": "China says its coast guard expelled a Japanese "
                    "fishing boat near disputed East China Sea islands.",
        "source": "Reuters / Xinhua — 6 December 2026",
    },
    {
        "tag": "USA",
        "title": "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
        "subtitle": "Nidal Hasan executed, the first U.S. military "
                    "execution since 1961; he killed 13 in the 2009 attack.",
        "source": "Reuters / Al Jazeera — 6 December 2026",
    },
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAGE_BG)
    draw = ImageDraw.Draw(img)

    # --- Header bar -----------------------------------------------------
    header_h = 104
    draw.rectangle([0, 0, WIDTH, header_h], fill=NAVY)
    header_font = ImageFont.truetype(BOLD, 44)
    header_text = "WORLD NEWS — 6 DECEMBER 2026"
    tw = draw.textlength(header_text, font=header_font)
    draw.text(((WIDTH - tw) / 2, (header_h - 44) / 2 - 4),
              header_text, font=header_font, fill=(255, 255, 255))

    # --- Cards ----------------------------------------------------------
    margin = 20
    gap = 12
    top = header_h + margin
    bottom = HEIGHT - margin
    card_h = (bottom - top - gap * (len(STORIES) - 1)) // len(STORIES)
    card_w = WIDTH - 2 * margin
    pad = 26

    tag_font = ImageFont.truetype(BOLD, 22)
    title_font = ImageFont.truetype(BOLD, 30)
    sub_font = ImageFont.truetype(REGULAR, 22)
    source_font = ImageFont.truetype(REGULAR, 20)

    for i, story in enumerate(STORIES):
        y0 = top + i * (card_h + gap)
        y1 = y0 + card_h
        draw.rounded_rectangle([margin, y0, margin + card_w, y1],
                               radius=10, fill=CARD_BG)
        x = margin + pad
        text_w = card_w - 2 * pad
        cy = y0 + 12

        # Tag
        draw.text((x, cy), story["tag"], font=tag_font, fill=TAG_COLOR)
        cy += 26

        # Title (single line; verified to fit at 30px bold)
        title = story["title"]
        assert draw.textlength(title, font=title_font) <= text_w, title
        draw.text((x, cy), title, font=title_font, fill=TITLE_COLOR)
        cy += 40

        # Subtitle, wrapped to at most two lines
        lines = wrap(draw, story["subtitle"], sub_font, text_w)
        assert len(lines) <= 2, story["subtitle"]
        for line in lines:
            draw.text((x, cy), line, font=sub_font, fill=SUB_COLOR)
            cy += 26

        # Source line pinned near the card bottom
        draw.text((x, y1 - 30), story["source"],
                  font=source_font, fill=SOURCE_COLOR)

    img.save(OUTPUT, format="PNG", optimize=True)
    print(f"wrote {OUTPUT} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
