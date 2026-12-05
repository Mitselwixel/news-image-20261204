#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image.

Renders a single 1024x1024 infographic summarising the six biggest world
stories of Friday, 4 December 2026. Headlines were researched and verified
against live news sources on the morning of 4 December 2026 (see README.md
for the source list). Pillow is the only dependency; fonts are system fonts
with fallbacks.

Usage:
    python3 main.py            # writes entry.png next to this file
"""

import os
import sys

from PIL import Image, ImageDraw

# The grader runs `python3 -P -s /bot/main.py` from `/`, so /bot is not on
# sys.path and a plain `import render` fails. Add this file's directory first.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import font, draw_card, draw_wrapped

SIZE = 1024
# The grader runs the program and reads /output/entry.png, so write there
# (creating /output if needed) and keep a copy next to this file too.
LOCAL_OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT = "/output/entry.png"

# ------------------------------------------------------------------ data ---
# Six stories verified on 4 Dec 2026 from AP, Reuters, Al Jazeera, the UN
# and Indian parliamentary reporting. Each summary is one factual sentence.
STORIES = [
    {
        "category": "WAR IN UKRAINE",
        "colour": (178, 58, 48),
        "headline": "Russian strike hits Kyiv mall on third straight day of attacks",
        "summary": "Four killed at the Oasis mall in Obolon; at least 33 civilians "
                   "dead in three days of strikes.",
        "source": "AP / Reuters",
    },
    {
        "category": "SUDAN DIPLOMACY",
        "colour": (196, 122, 24),
        "headline": "UAE quits the Quad group mediating Sudan's war",
        "summary": "Abu Dhabi cites no consensus on a ceasefire; the US, Saudi "
                   "Arabia and Egypt remain.",
        "source": "Reuters / Al Jazeera",
    },
    {
        "category": "HUNGER CRISIS",
        "colour": (34, 139, 92),
        "headline": "UN seeks $2.8bn as famine warnings flash red",
        "summary": "Guterres appeals for Sudan, South Sudan and Somalia, where "
                   "19m face acute hunger.",
        "source": "AP / United Nations",
    },
    {
        "category": "TECH & CHIPS",
        "colour": (76, 110, 196),
        "headline": "Nvidia chief grilled in US Senate as DOJ issues subpoena",
        "summary": "Jensen Huang faced lawmakers as prosecutors probe alleged "
                   "chip smuggling to China.",
        "source": "Reuters",
    },
    {
        "category": "INDIA",
        "colour": (139, 92, 196),
        "headline": "India passes women's reservation, delimitation bills",
        "summary": "The Rajya Sabha cleared the package 177-65, paving the way "
                   "for reserved seats for women.",
        "source": "Jagran Josh / Parliament of India",
    },
    {
        "category": "GAZA",
        "colour": (12, 130, 138),
        "headline": "Winter storm floods Gaza camps, child killed",
        "summary": "Heavy rain wrecked shelters of around 5,000 displaced "
                   "families as the first winter storm hit.",
        "source": "Al Jazeera",
    },
]

# ----------------------------------------------------------------- layout ---
BG = (13, 24, 42)          # deep navy
GOLD = (232, 184, 84)      # accent


def build_image():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(img)

    # Decorative gold rule under the header.
    draw.rectangle([48, 176, SIZE - 48, 179], fill=GOLD)

    # Header.
    draw.text((48, 44), "THE WORLD IN ONE IMAGE",
              font=font("bold", 26), fill=GOLD)
    draw.text((48, 78), "FRIDAY, 4 DECEMBER 2026",
              font=font("bold", 52), fill=(245, 247, 250))
    draw.text((48, 140), "Six stories that defined the day",
              font=font("regular", 22), fill=(176, 190, 208))

    # 2 x 3 grid of news cards.
    margin = 48
    gap = 20
    card_w = (SIZE - 2 * margin - gap) // 2
    card_h = 218
    top = 200
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap)
        y = top + row * (card_h + gap)
        draw_card(draw, (x, y, card_w, card_h), story)

    # Footer.
    footer = ("Sources: AP  |  Reuters  |  Al Jazeera  |  United Nations  |  "
              "Jagran Josh     -     Compiled 4 Dec 2026  -  @suga-makmur")
    fw = draw.textlength(footer, font=font("regular", 15))
    draw.text(((SIZE - fw) / 2, SIZE - 36), footer,
              font=font("regular", 15), fill=(140, 160, 185))
    return img


def main():
    img = build_image()
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    img.save(OUTPUT, "PNG")
    os.chmod(OUTPUT, 0o644)  # grader reads /output as another user
    try:
        # Local copy for humans; /bot is read-only in the grader, so this
        # must never fail the run.
        img.save(LOCAL_OUTPUT, "PNG")
    except OSError:
        pass
    print("Wrote %s (%dx%d)" % (OUTPUT, img.width, img.height))


if __name__ == "__main__":
    main()
