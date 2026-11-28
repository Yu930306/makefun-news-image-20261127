# Draws entry.png: a one-page newspaper front page summing up the world news
# of Friday 27 November 2026. All facts are hardcoded (no network, no clock,
# no randomness) so the output is byte-for-byte deterministic.
# Run: python3 draw.py  -> writes entry.png next to this file.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (185, 138, 31)
GREY = (90, 90, 90)
RULE = (200, 192, 175)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (region, tag colour, headline, summary) — every fact verified against
# wire-report summaries of 27 Nov 2026 (see SOURCES.md).
STORIES = [
    ("EUROPE", (31, 78, 121),
     "EU leaders fail to agree Ukraine loan",
     "After 12+ hours in Brussels, leaders leave the 2028\u201334 budget and a "
     "\u20ac45bn loan for Ukraine undecided until December."),
    ("MIDDLE EAST", (139, 37, 0),
     "Drone strike kills two Italians in Kuwait",
     "Two Italian technicians die in a drone attack on a Kuwaiti military site; "
     "Italy and Kuwait blame Iran, which denies involvement."),
    ("NORTH AMERICA", (46, 107, 52),
     "Thanksgiving storms cut power to 800,000+",
     "Storms lash both US coasts on Thanksgiving, leaving 800,000+ homes dark "
     "and forcing New York's Macy's parade to be postponed."),
    ("MIDDLE EAST", (139, 37, 0),
     "Houthi strike hits Saudi Aramco refinery",
     "An attack on the Jazan refinery kills one worker and halts some "
     "operations, lifting oil prices."),
    ("UKRAINE", (31, 78, 121),
     "Russia fires 155 drones at Ukraine",
     "An overnight barrage hits 27 locations; defences down 110 drones and "
     "one person is killed in Zaporizhzhia."),
    ("OCEANIA", (91, 58, 140),
     "New Zealand coalition one seat short",
     "The final count leaves the ruling coalition with 65 of 130 seats; the "
     "new Opportunity Party, with seven, will decide the next government."),
]

MARKETS = "MARKETS  ·  Brent crude $97.71, first weekly gain in a month  ·  Shanghai stocks +3.7%"


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    f_title = ImageFont.truetype(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 22), title,
           font=f_title, fill=(255, 255, 255))
    f_date = ImageFont.truetype(SANS_B, 25)
    date = "F R I D A Y ,  2 7  N O V E M B E R  2 0 2 6"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 96), date,
           font=f_date, fill=(201, 162, 39))
    d.line([0, 148, W, 148], fill=GOLD, width=4)

    # --- standfirst ---
    f_stand = ImageFont.truetype(SERIF, 23)
    stand = "Six stories that defined the day"
    d.text(((W - d.textlength(stand, font=f_stand)) / 2, 168), stand,
           font=f_stand, fill=GREY)

    # --- story grid: 2 columns x 3 rows ---
    mx, gap = 48, 32
    col_w = (W - 2 * mx - gap) // 2
    top, row_h = 216, 222
    f_tag = ImageFont.truetype(SANS_B, 17)
    f_head = ImageFont.truetype(SERIF_B, 27)
    f_body = ImageFont.truetype(SANS, 19)

    for i, (region, colour, head, body) in enumerate(STORIES):
        cx = mx + (i % 2) * (col_w + gap)
        cy = top + (i // 2) * row_h
        d.text((cx, cy), region, font=f_tag, fill=colour)
        d.line([cx, cy + 28, cx + 44, cy + 28], fill=colour, width=3)
        y = cy + 42
        for line in wrap(d, head, f_head, col_w):
            d.text((cx, y), line, font=f_head, fill=INK)
            y += 34
        y += 6
        for line in wrap(d, body, f_body, col_w):
            d.text((cx, y), line, font=f_body, fill=(60, 60, 60))
            y += 26
        # divider between rows
        if i // 2 < 2:
            d.line([cx, top + (i // 2 + 1) * row_h - 18,
                    cx + col_w, top + (i // 2 + 1) * row_h - 18],
                   fill=RULE, width=1)

    # --- markets strip ---
    my = top + 3 * row_h + 6
    d.rectangle([0, my, W, my + 62], fill=NAVY)
    f_mkt = ImageFont.truetype(SANS_B, 20)
    d.text(((W - d.textlength(MARKETS, font=f_mkt)) / 2, my + 19), MARKETS,
           font=f_mkt, fill=(255, 255, 255))

    # --- footer ---
    f_foot = ImageFont.truetype(SANS, 15)
    foot = "Compiled from wire reports  ·  27 November 2026"
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, my + 74), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
