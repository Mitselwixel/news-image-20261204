"""Render helpers for the 4 December 2026 world-news summary image.

Pure Pillow drawing helpers: font loading with fallbacks, word wrapping and
the news-card layout. No network access, no external assets.
"""

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- fonts ---
_FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
}

_cache = {}


def font(kind, size):
    """Return a TrueType font of the requested kind/size (cached)."""
    key = (kind, size)
    if key in _cache:
        return _cache[key]
    for path in _FONT_CANDIDATES[kind]:
        try:
            f = ImageFont.truetype(path, size)
            _cache[key] = f
            return f
        except (OSError, IOError):
            continue
    f = ImageFont.load_default()
    _cache[key] = f
    return f


# -------------------------------------------------------------- wrapping ---
def wrap(draw, text, font_obj, max_width):
    """Word-wrap *text* to lines that fit *max_width* pixels."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font_obj) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, xy, text, font_obj, fill, max_width, line_height):
    """Draw word-wrapped text; returns the y coordinate after the last line."""
    x, y = xy
    for line in wrap(draw, text, font_obj, max_width):
        draw.text((x, y), line, font=font_obj, fill=fill)
        y += line_height
    return y


# ----------------------------------------------------------------- card ---
def draw_card(draw, box, item):
    """Draw one news card: coloured category chip, headline, summary, source.

    box: (x, y, width, height). item: dict with keys category, colour,
    headline, summary, source.
    """
    x, y, w, h = box
    card_fill = (22, 38, 62)          # slightly lighter than the background
    card_edge = (52, 84, 124)
    draw.rounded_rectangle([x, y, x + w, y + h], radius=18,
                           fill=card_fill, outline=card_edge, width=2)

    pad = 22
    inner_w = w - 2 * pad
    cx, cy = x + pad, y + 18

    # Category chip.
    chip_font = font("bold", 15)
    chip_text = item["category"]
    chip_w = int(draw.textlength(chip_text, font=chip_font)) + 22
    chip_h = 28
    draw.rounded_rectangle([cx, cy, cx + chip_w, cy + chip_h], radius=14,
                           fill=item["colour"])
    draw.text((cx + 11, cy + 5), chip_text, font=chip_font, fill=(255, 255, 255))
    cy += chip_h + 12

    # Headline (bold, up to 3 lines).
    head_font = font("bold", 23)
    cy = draw_wrapped(draw, (cx, cy), item["headline"], head_font,
                      (245, 247, 250), inner_w, 29)

    # Summary (regular), truncated with an ellipsis so it never reaches
    # the source line pinned near the bottom of the card.
    cy += 6
    sum_font = font("regular", 17)
    source_top = y + h - 36
    max_sum_lines = max(1, int((source_top - cy) // 23))
    sum_lines = wrap(draw, item["summary"], sum_font, inner_w)
    if len(sum_lines) > max_sum_lines:
        sum_lines = sum_lines[:max_sum_lines]
        last = sum_lines[-1]
        while last and draw.textlength(last + " ...", font=sum_font) > inner_w:
            last = last.rsplit(" ", 1)[0]
        sum_lines[-1] = last + " ..."
    for line in sum_lines:
        draw.text((cx, cy), line, font=sum_font, fill=(196, 209, 224))
        cy += 23

    # Source line pinned to the bottom of the card.
    src_font = font("regular", 14)
    draw.text((cx, y + h - 30), "Source: " + item["source"],
              font=src_font, fill=(140, 160, 185))
