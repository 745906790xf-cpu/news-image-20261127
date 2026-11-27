#!/usr/bin/env python3
"""Render a 1024x1024 newspaper front page for Friday, 27 November 2026."""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 247, 238)
INK = (22, 22, 22)
ACCENT = (160, 28, 28)
MUTED = (95, 90, 82)
CARD_BG = (255, 255, 255)
RULE = (40, 40, 40)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(name, size):
    path = os.path.join(FONT_DIR, name)
    if os.path.exists(path):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def fonts():
    return {
        "masthead": load_font("DejaVuSerif-Bold.ttf", 64),
        "date": load_font("DejaVuSans.ttf", 19),
        "headline": load_font("DejaVuSerif-Bold.ttf", 30),
        "body": load_font("DejaVuSans.ttf", 15),
        "small": load_font("DejaVuSans.ttf", 13),
        "card_title": load_font("DejaVuSans-Bold.ttf", 16),
        "card_body": load_font("DejaVuSans.ttf", 13),
        "num": load_font("DejaVuSans-Bold.ttf", 26),
        "num_label": load_font("DejaVuSans.ttf", 11),
    }


def _truncate(draw, text, font, max_width):
    """Shorten a single over-wide token with an ellipsis so it fits."""
    while text and draw.textlength(text + "...", font=font) > max_width:
        text = text[:-1]
    return text + "..." if text else "..."


def wrap(draw, text, font, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        if draw.textlength(word, font=font) > max_width:
            word = _truncate(draw, word, font, max_width)
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, font, fill, max_width, leading=18, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, font, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


CARDS = [
    ("PARADE PAUSED",
     "Macy's Thanksgiving parade postponed for the first time in 100 years as storms swept the US."),
    ("CAIRO CRASH",
     "Fuel tanker crash and fire kills at least 31 near Cairo."),
    ("BANGKOK BLAZE",
     "Blast and fire at Bangkok's Bangchak oil refinery."),
    ("NVIDIA HALT",
     "Nvidia halts server shipments to four Southeast Asian countries."),
    ("MUSK PLEDGE",
     "Elon Musk pledges two SpaceX shares to every child in America (~$18bn)."),
    ("SHENZHOU-24 FIRST",
     "Pakistani astronaut becomes the first foreigner to fly on a Chinese space mission (Shenzhou-24)."),
]

ALSO = [
    "US tariff rises on China, the EU and Brazil",
    "Saudi Arabia shoots down missiles aimed at Riyadh again",
    "Trump and Rutte warn Russia not to widen the Ukraine war",
    "Kim Jong Un vows to expand North Korea's nuclear arsenal",
    "Cyril Ramaphosa wins his court bid against an impeachment report",
    "EU leaders weigh a \u20ac1.6 trillion budget and more Ukraine aid",
    "Nepal moves to declare 213 missing in floods presumed dead",
    "Ebola outbreak in DR Congo passes 12,000 confirmed cases",
]

NUMBERS = [
    ("25%", "tariff proposed"),
    ("31", "dead near Cairo"),
    ("$18bn", "Musk pledge"),
    ("213", "missing in Nepal"),
    ("12,000", "Ebola cases"),
]


def render(out_path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f = fonts()
    margin = 36

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f["masthead"])
    d.text(((W - tw) / 2, 22), title, font=f["masthead"], fill=INK)
    d.line([margin, 102, W - margin, 102], fill=RULE, width=3)
    dateline = "Friday, 27 November 2026  \u00b7  International Edition  \u00b7  No. 27,112"
    dw = d.textlength(dateline, font=f["date"])
    d.text(((W - dw) / 2, 112), dateline, font=f["date"], fill=MUTED)
    d.line([margin, 142, W - margin, 142], fill=RULE, width=1)

    y = 152
    d.rectangle([margin, y, W - margin, y + 62], fill=(34, 34, 34))
    col_w = (W - 2 * margin) / len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        cx = margin + col_w * i + col_w / 2
        nw = d.textlength(num, font=f["num"])
        d.text((cx - nw / 2, y + 6), num, font=f["num"], fill=(255, 235, 180))
        lw = d.textlength(label, font=f["num_label"])
        d.text((cx - lw / 2, y + 40), label, font=f["num_label"], fill=(230, 230, 230))
    y += 74

    lead_x, lead_w = margin, 620
    d.text((lead_x, y), "LEAD STORY", font=f["small"], fill=ACCENT)
    y += 20
    y = draw_wrapped(
        d, (lead_x, y),
        "Trump proposes 25% tariff on Indian goods after two Section 301 investigations",
        f["headline"], INK, lead_w, leading=36)
    y += 6
    draw_wrapped(
        d, (lead_x, y),
        "Washington moved on Friday to levy a 25% tariff on Indian goods, "
        "citing findings from two Section 301 investigations. New Delhi called "
        "the step unjustified, and exporters warned of higher prices on both sides.",
        f["body"], (50, 50, 50), lead_w, leading=20, max_lines=5)

    # Globe sits in the free block to the right of the lead text, fully
    # inside the canvas and clear of the card grid below (grid starts 470).
    gx, gy, gr = 810, 340, 78
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=INK, width=3)
    for frac in (-0.55, 0.0, 0.55):
        rx = gr * (1 - frac * frac) ** 0.5
        d.ellipse([gx - rx, gy - gr, gx + rx, gy + gr], outline=MUTED, width=1)
    d.line([gx - gr, gy, gx + gr, gy], fill=MUTED, width=1)
    d.line([gx - gr, gy - 34, gx + gr, gy - 34], fill=MUTED, width=1)
    d.line([gx - gr, gy + 34, gx + gr, gy + 34], fill=MUTED, width=1)
    # (name, dx, dy, label_side) -- labels flip left near the right edge.
    places = [("Washington", -30, -22, 1), ("New Delhi", 30, -2, -1),
              ("Cairo", 2, 18, 1), ("Bangkok", 48, 32, -1)]
    for name, dx, dy, side in places:
        px, py = gx + dx, gy + dy
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=ACCENT)
        if side > 0:
            d.text((px + 8, py - 7), name, font=f["small"], fill=INK)
        else:
            nw = d.textlength(name, font=f["small"])
            d.text((px - 8 - nw, py - 7), name, font=f["small"], fill=INK)
    cap = "Where the news happened"
    cw = d.textlength(cap, font=f["small"])
    d.text((gx - cw / 2, gy + gr + 8), cap, font=f["small"], fill=MUTED)

    grid_y = 470
    gap = 14
    card_w = (W - 2 * margin - gap) // 2
    card_h = 108
    for idx, (card_title, body) in enumerate(CARDS):
        cx = margin + (idx % 2) * (card_w + gap)
        cy = grid_y + (idx // 2) * (card_h + gap)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=CARD_BG, outline=RULE, width=1)
        d.rectangle([cx, cy, cx + 6, cy + card_h], fill=ACCENT)
        draw_wrapped(d, (cx + 16, cy + 10), card_title, f["card_title"], INK, card_w - 28, leading=19, max_lines=1)
        draw_wrapped(d, (cx + 16, cy + 34), body, f["card_body"], (55, 55, 55), card_w - 28, leading=17, max_lines=4)

    list_y = grid_y + 3 * (card_h + gap) + 6
    d.line([margin, list_y, W - margin, list_y], fill=RULE, width=2)
    list_y += 10
    d.text((margin, list_y), "ALSO ON FRIDAY", font=f["card_title"], fill=ACCENT)
    list_y += 24
    half = (len(ALSO) + 1) // 2
    col_w2 = (W - 2 * margin - gap) // 2
    for col in range(2):
        for row, item in enumerate(ALSO[col * half:(col + 1) * half]):
            n = col * half + row + 1
            ix = margin + col * (col_w2 + gap)
            iy = list_y + row * 30
            lines = wrap(d, f"{n}. {item}", f["small"], col_w2)
            for j, line in enumerate(lines[:2]):
                d.text((ix, iy + j * 15), line, font=f["small"], fill=(45, 45, 45))

    d.line([margin, H - 34, W - margin, H - 34], fill=RULE, width=1)
    foot = "Compiled from wire reports \u00b7 Front page generated for the make.fun news-image-20261127 entry"
    fw = d.textlength(foot, font=f["small"])
    d.text(((W - fw) / 2, H - 26), foot, font=f["small"], fill=MUTED)

    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    img.save(out_path, format="PNG")
    # Sanity check: the saved file must reopen at exactly the canvas size.
    with Image.open(out_path) as check:
        if check.size != (W, H):
            raise ValueError(f"unexpected poster size {check.size}, expected {(W, H)}")
    return out_path


def main(argv):
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)), "poster.png")
    out = argv[1] if len(argv) > 1 else default
    try:
        render(out)
    except Exception as exc:  # surface a clean message, keep non-zero exit
        print(f"error: failed to render poster: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
