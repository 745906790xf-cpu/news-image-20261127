"""Draw the 27 November 2026 world-news poster.

One 1024x1024 newspaper front page for Friday 27 November 2026:
masthead and dateline, a "day in numbers" strip, one lead story next
to a dateline globe, six story cards in two columns, and a numbered
"Also on Friday" list of eight more stories. Run it directly or
through main.py; the output is deterministic (two runs, same bytes).

Every headline was checked against wire and press reports on the day
(AP, Reuters, NDTV, Economic Times, Manila Times, Times Now, Edex
Live). Lead: Donald Trump announces a proposed 25% tariff on Indian
goods after two Section 301 investigations.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
PAPER = (247, 243, 230)
INK = (20, 20, 20)
RULE = (20, 20, 20)
RED = (150, 30, 30)
GREY = (92, 88, 78)
BLUE = (30, 60, 96)
FAINT = (198, 192, 176)
GLOBE_LINE = (118, 143, 173)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(f"{FONTS}/{name}", size)


SERIF = lambda s: load("DejaVuSerif-Bold.ttf", s)
BOLD = lambda s: load("DejaVuSans-Bold.ttf", s)
PLAIN = lambda s: load("DejaVuSans.ttf", s)


def fit_lines(draw, text, fnt, width):
    """Greedy word wrap; returns the lines that fit inside width."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(draw, x, y, width, text, fnt, fill, leading):
    """Draw wrapped text; returns the y below the last line."""
    for line in fit_lines(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story(draw, x, y, width, tag, head, body, head_px=22, body_px=15):
    """A kicker + headline + summary block; returns the y below it."""
    draw.text((x, y), tag, font=BOLD(15), fill=RED)
    y += 23
    y = para(draw, x, y, width, head, BOLD(head_px), INK, head_px + 5)
    y += 3
    y = para(draw, x, y, width, body, PLAIN(body_px), GREY, body_px + 5)
    return y


def dateline_globe(draw, cx, cy, r):
    """Schematic globe with the cities where the day's stories broke."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    for frac in (-0.66, -0.33, 0.0, 0.33, 0.66):
        half = r * (1 - frac * frac) ** 0.5
        draw.ellipse([cx - half, cy - r, cx + half, cy + r],
                     outline=GLOBE_LINE, width=1)
        draw.line([cx - half, cy + frac * r, cx + half, cy + frac * r],
                  fill=GLOBE_LINE, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=GLOBE_LINE, width=1)
    marks = [
        (-0.62, -0.18, "WASHINGTON", -104, -5),
        (-0.55, 0.30, "NEW YORK", -8, 12),
        (0.28, -0.45, "BEIJING", 12, -18),
        (0.42, 0.05, "CAIRO", 14, -5),
        (0.48, 0.38, "BANGKOK", 14, 2),
    ]
    for dx, dy, label, tx, ty in marks:
        px, py = cx + dx * r, cy + dy * r
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
        draw.text((px + tx, py + ty), label, font=BOLD(10), fill=BLUE)


def draw_page(path):
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    m = 44
    right = PAGE - m

    # Masthead.
    y = 28
    title = "THE WORLD TODAY"
    w = d.textlength(title, font=SERIF(62))
    d.text(((PAGE - w) / 2, y), title, font=SERIF(62), fill=INK)
    y += 78
    d.line([(m, y), (right, y)], fill=RULE, width=3)
    d.line([(m, y + 6), (right, y + 6)], fill=RULE, width=1)
    y += 14
    d.text((m, y), "Friday, 27 November 2026", font=BOLD(18), fill=INK)
    tag = "One image  •  One day  •  The world in a page"
    tw = d.textlength(tag, font=PLAIN(18))
    d.text((right - tw, y), tag, font=PLAIN(18), fill=GREY)
    y += 34
    d.line([(m, y), (right, y)], fill=RULE, width=2)

    # Day in numbers (shrink the font until the strip fits the page).
    y += 10
    nums = ("THE DAY IN NUMBERS  •  25% tariff on India  •  "
            "31 killed near Cairo  •  1m satellites cleared  •  "
            "$18bn SpaceX shares  •  213 missing in Nepal  •  "
            "12,000 Ebola cases")
    num_px = 12
    while d.textlength(nums, font=BOLD(num_px)) > right - m and num_px > 9:
        num_px -= 1
    w = d.textlength(nums, font=BOLD(num_px))
    d.text(((PAGE - w) / 2, y), nums, font=BOLD(num_px), fill=BLUE)
    y += 26
    d.line([(m, y), (right, y)], fill=RULE, width=1)

    # Lead story left, globe right.
    y += 14
    lead_bottom = story(
        d, m, y, 648,
        "UNITED STATES  —  LEAD STORY",
        "Trump proposes a 25% tariff on Indian goods",
        "The rate follows two Section 301 investigations into imports "
        "linked to alleged forced labour and industrial overcapacity, "
        "and lands days after a trade deal was struck.",
        head_px=38, body_px=20)
    dateline_globe(d, 832, 262, 76)
    cap = "Where today's stories broke"
    cw = d.textlength(cap, font=PLAIN(13))
    d.text((832 - cw / 2, 344), cap, font=PLAIN(13), fill=GREY)
    y = max(lead_bottom, 360)
    d.line([(m, y), (right, y)], fill=RULE, width=1)

    # Six stories, two columns, three rows.
    cards = [
        ("UNITED STATES",
         "Macy's Thanksgiving parade postponed, a first in 100 years",
         "Heavy rain, wind and flooding swept much of the US on the "
         "holiday; the parade was called off over the storm."),
        ("EGYPT",
         "Fuel tanker crash and fire kills at least 31 near Cairo",
         "The tanker crashed on a highway and set off a massive fire; "
         "police detained the driver."),
        ("THAILAND",
         "Blast and fire at Bangkok oil refinery; all units shut",
         "Several people were hurt at the Bangchak refinery, which "
         "closed every unit after the explosion."),
        ("TECHNOLOGY",
         "Nvidia halts server shipments to four Southeast Asian states",
         "The reported halt follows Washington's export controls on "
         "advanced AI hardware."),
        ("SPACE",
         "Musk: every child in America gets two SpaceX shares",
         "The pledge is put at about $18 billion; SpaceX was also "
         "cleared to launch up to a million satellites."),
        ("CHINA",
         "Pakistani astronaut is the first foreigner on a Chinese mission",
         "Shenzhou-24 carried three astronauts to the Tiangong space "
         "station, a first for a non-Chinese crew member."),
    ]
    col_w = (right - m - 28) // 2
    top = y + 14
    row_h = 130
    for i, (tag, head, body) in enumerate(cards):
        cx = m + (i % 2) * (col_w + 28)
        cy = top + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(m + col_w + 14, cy + 4),
                    (m + col_w + 14, cy + row_h - 12)],
                   fill=FAINT, width=1)
        story(d, cx, cy, col_w, tag, head, body)
        if i // 2 < 2:
            d.line([(m, cy + row_h - 6), (right, cy + row_h - 6)],
                   fill=FAINT, width=1)

    # Also on Friday: eight more verified stories, numbered, two columns.
    y = top + 3 * row_h + 8
    d.text((m, y), "ALSO ON FRIDAY", font=BOLD(16), fill=RED)
    more = [
        "US to raise tariffs on China, the EU and Brazil over subsidised factories",
        "Saudis shoot down missiles targeting Riyadh again",
        "Trump and Rutte warn Russia: do not widen the Ukraine war",
        "Kim vows to expand North Korea's nuclear arsenal despite Trump's overture",
        "Ramaphosa wins court bid to overturn an impeachment report",
        "EU leaders weigh a €1.6 trillion budget and more aid for Ukraine",
        "Nepal moves to declare 213 Indians missing in floods presumed dead",
        "Ebola outbreak in DR Congo passes 12,000 confirmed cases",
    ]
    ay = y + 26
    for i, item in enumerate(more):
        ax = m + (i % 2) * (col_w + 28)
        ayy = ay + (i // 2) * 36
        num = f"{i + 1}."
        d.text((ax, ayy), num, font=BOLD(14), fill=RED)
        nw = d.textlength(num + " ", font=BOLD(14))
        yy = ayy
        for line in fit_lines(d, item, PLAIN(14), col_w - nw):
            d.text((ax + nw, yy), line, font=PLAIN(14), fill=INK)
            yy += 18

    # Footer.
    fy = PAGE - 34
    d.line([(m, fy - 12), (right, fy - 12)], fill=RULE, width=1)
    foot = ("Every story here broke or was first reported 26–27 Nov 2026.  "
            "Sources: AP, Reuters, NDTV, Economic Times, Manila Times, "
            "Times Now, Edex Live")
    w = d.textlength(foot, font=PLAIN(13))
    d.text(((PAGE - w) / 2, fy), foot, font=PLAIN(13), fill=GREY)

    img.save(path, format="PNG")
    return path


if __name__ == "__main__":
    import sys
    draw_page(sys.argv[1] if len(sys.argv) > 1 else "poster.png")
