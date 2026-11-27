#!/usr/bin/env python3
"""Render the front page of THE WORLD for Thursday 26 November 2026.

Deterministic: no timestamps, no randomness, fixed fonts and layout.
Output: entry.png, 1024 x 1024.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
PAPER = (253, 252, 246)
INK = (17, 17, 17)
RED = (178, 32, 44)
DARKBLUE = (26, 42, 74)
GREY = (110, 110, 105)
LIGHTGREY = (200, 200, 192)
RULE = (60, 60, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, width=2, fill=RULE):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def draw_tanker_scene(draw, x, y, w, h):
    """Flat stylised night scene: highway, tanker truck, flames, smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 24, 38))
    draw.rectangle([x, y + h - 52, x + w, y + h - 46], fill=(70, 70, 90))
    for bx, bw, bh in [(20, 46, 30), (90, 30, 40), (150, 52, 24), (250, 34, 36),
                       (320, 48, 26), (400, 30, 32)]:
        draw.rectangle([x + bx, y + h - 46 - bh, x + bx + bw, y + h - 46],
                       fill=(52, 52, 72))
    # road
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(58, 58, 64))
    for dx in range(0, w, 44):
        draw.rectangle([x + dx + 6, y + h - 24,
                        min(x + dx + 30, x + w), y + h - 20],
                       fill=(220, 200, 90))
    # flames behind the tanker
    flame_cols = [(255, 140, 0), (255, 90, 0), (255, 200, 40)]
    for i, (fx, fw, fh) in enumerate([(150, 70, 72), (185, 56, 92), (215, 64, 66)]):
        c = flame_cols[i % 3]
        draw.polygon([(x + fx, y + h - 46), (x + fx + fw // 2, y + h - 46 - fh),
                      (x + fx + fw, y + h - 46)], fill=c)
    # smoke
    for sx, sy, sr in [(180, 44, 18), (215, 30, 23), (255, 42, 16), (150, 34, 13)]:
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(120, 120, 128))
    # tanker truck silhouette
    tx, ty = x + 130, y + h - 46 - 56
    draw.rounded_rectangle([tx, ty, tx + 190, ty + 40], radius=6, fill=(200, 200, 205))
    draw.rounded_rectangle([tx + 196, ty + 10, tx + 252, ty + 40], radius=5,
                           fill=(170, 170, 176))
    draw.rectangle([tx + 202, ty + 16, tx + 228, ty + 30], fill=(24, 24, 38))
    for wx in (tx + 30, tx + 80, tx + 150, tx + 225):
        draw.ellipse([wx - 11, ty + 34, wx + 11, ty + 54], fill=(10, 10, 12))
        draw.ellipse([wx - 4, ty + 41, wx + 4, ty + 49], fill=(140, 140, 145))
    # caption bar
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(0, 0, 0))
    draw.text((x + 10, y + h - 19),
              "A tanker burns on Cairo's Ring Road.  ILLUSTRATION",
              font=font(SANS, 13), fill=(235, 235, 230))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    cw = x1 - x0  # 952

    # ---------- masthead ----------
    y = 14
    rule(d, x0, y, cw, width=3)
    y += 6
    mast = font(SERIF, 76)
    title = "THE WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 90
    rule(d, x0, y, cw, width=2)
    y += 7
    small = font(SANS_BOLD, 16)
    d.text((x0, y), "THURSDAY 26 NOVEMBER 2026", font=small, fill=INK)
    rt = "WORLD NEWS IN ONE PAGE  •  No. 331"
    d.text((x1 - d.textlength(rt, font=small), y), rt, font=small, fill=INK)
    y += 23
    rule(d, x0, y, cw, width=3)
    y += 10

    # ---------- lead story ----------
    d.text((x0, y), "CAIRO, EGYPT", font=font(SANS_BOLD, 18), fill=RED)
    y += 24
    y = draw_wrapped(d, x0, y, "Tanker blast kills 31 in Cairo",
                     font(SERIF, 44), cw, 48)
    y += 4
    lead_top = y
    body_w = 430
    by = draw_wrapped(
        d, x0, lead_top,
        "A fuel tanker overturned and exploded on the Ring Road in Giza, "
        "killing 31 people and charring 27 vehicles in one of Egypt's "
        "deadliest road disasters in years.",
        font(SERIF_REG, 18), body_w, 25)
    by += 5
    by = draw_wrapped(
        d, x0, by,
        "The driver was arrested after police said he was speeding at "
        "110 km/h. Egypt's health minister visited hospitals treating "
        "the injured as the death toll rose through the day.",
        font(SANS, 15), body_w, 21)
    ill_x = x0 + body_w + 22
    ill_w = cw - body_w - 22
    draw_tanker_scene(d, ill_x, lead_top, ill_w, 150)
    y = max(by, lead_top + 150) + 10
    rule(d, x0, y, cw, width=2)
    y += 10

    # ---------- middle grid: 2 cols x 3 stories ----------
    col_w = (cw - 28) // 2
    stories = [
        ("WASHINGTON", "US unveils new tariffs on 14 economies",
         "Washington proposed fresh tariffs on 14 partners, with duties on "
         "China capped at 20%. A hearing is set for 25 January."),
        ("KYIV", "Missiles hit Kyiv mall as 113 drones fly in",
         "Russian missiles struck a shopping centre in Kyiv, wounding "
         "seven, and grain ships were damaged near Odesa overnight."),
        ("RIYADH", "Houthis strike Saudi Red Sea port",
         "A projectile hit Jizan Port on Saudi Arabia's Red Sea coast. "
         "The coalition said it downed drones near Jeddah and missiles "
         "over Riyadh."),
        ("STRAIT OF HORMUZ", "Supertanker 'hit by mine' near Hormuz",
         "Iran's Revolutionary Guard said a supertanker carrying more "
         "than two million barrels was hit by a mine near Khasab."),
        ("GAZA", "Israeli strikes kill nine in Gaza",
         "Strikes in Deir al-Balah killed nine Palestinians, including a "
         "Hamas-appointed deputy education minister, on a third straight "
         "night of attacks despite a year-old ceasefire."),
        ("BRUSSELS", "EU splits on budget, picks new ECB chief",
         "EU leaders failed to agree the bloc's 2028-2034 budget, but "
         "backed Spain's Pablo Hernandez de Cos to lead the ECB from "
         "February 2027."),
    ]
    row_h = 100
    for i, (kick, hd, body) in enumerate(stories):
        col = i % 2
        row = i // 2
        sx = x0 + col * (col_w + 28)
        sy = y + row * row_h
        d.text((sx, sy), kick, font=font(SANS_BOLD, 13), fill=RED)
        sy += 18
        sy = draw_wrapped(d, sx, sy, hd, font(SERIF, 19), col_w, 23)
        sy += 2
        draw_wrapped(d, sx, sy, body, font(SANS, 13), col_w, 17)
        if col == 0:
            d.line([(sx + col_w + 14, y + row * row_h),
                    (sx + col_w + 14, y + (row + 1) * row_h - 10)],
                   fill=LIGHTGREY, width=1)
    y += 3 * row_h
    rule(d, x0, y, cw, width=2)
    y += 9

    # ---------- in brief ----------
    d.text((x0, y), "IN BRIEF", font=font(SANS_BOLD, 15), fill=RED)
    y += 20
    briefs = [
        ("TRUMP ON IRAN:", "President Trump told US troops victory over Iran was "
         "\"at hand\" and urged Putin to halt aggression in Europe."),
        ("PARADE POSTPONED:", "The Macy's parade was postponed for the first time "
         "in 100 years as a storm cut power to 900,000."),
        ("UK MIGRATION:", "Net migration to Britain fell to 77,000 in the year to "
         "June 2026, the lowest since 1997 outside the pandemic years."),
        ("BOGOR MINE:", "Thirteen people died and 13 were trapped underground "
         "after flooding at an illegal gold mine in Bogor, Indonesia."),
        ("MARKETS:", "The Dow held above 50,000 at 50,182.95 as US markets "
         "closed for Thanksgiving after a wild eve-of-holiday rebound."),
        ("GERMANY:", "Police arrested two Iraqi suspects in Cologne and "
         "Heidelberg over an alleged plot to attack synagogues."),
        ("NORTH KOREA:", "Kim Jong Un vowed an irreversible nuclear build-up "
         "and accused the United States of escalating threats."),
        ("OBITUARY:", "Andy Taylor, the original guitarist of Duran Duran, "
         "died aged 65."),
    ]
    bcol_w = (cw - 28) // 2
    for i, (lead_in, txt) in enumerate(briefs):
        col = i % 2
        row = i // 2
        sx = x0 + col * (bcol_w + 28)
        sy = y + row * 35
        full = lead_in + " " + txt
        lines = wrap(d, full, font(SANS, 13), bcol_w)
        bold_f = font(SANS_BOLD, 13)
        reg_f = font(SANS, 13)
        first = lines[0]
        d.text((sx, sy), lead_in, font=bold_f, fill=INK)
        rest = first[len(lead_in):].lstrip()
        d.text((sx + d.textlength(lead_in + " ", font=bold_f), sy),
               rest, font=reg_f, fill=INK)
        for ln in lines[1:]:
            sy += 16
            d.text((sx, sy), ln, font=reg_f, fill=INK)
    y += 4 * 35 + 2
    rule(d, x0, y, cw, width=2)
    y += 8

    # ---------- sports strip ----------
    band_bottom = H - 30
    band_h = max(80, band_bottom - y)
    d.rectangle([x0, y, x1, y + band_h], fill=DARKBLUE)
    sy = y + 9
    d.text((x0 + 14, sy), "SPORT  •  NFL THANKSGIVING THRILLERS",
           font=font(SANS_BOLD, 15), fill=(255, 210, 60))
    sy += 25
    scores = [
        ("BEARS 39, LIONS 35", "Williams to Odunze, 3 seconds left"),
        ("EAGLES 39, COWBOYS 38", "Elliott kick caps 21-point rally"),
        ("BILLS 13, CHIEFS 10", "Bass walk-off kick as time expires"),
    ]
    sc_w = (cw - 28) // 3
    for i, (sc, note) in enumerate(scores):
        sx = x0 + 14 + i * (sc_w + 14)
        d.text((sx, sy), sc, font=font(SANS_BOLD, 15), fill=(255, 255, 255))
        d.text((sx, sy + 21), note, font=font(SANS, 12), fill=(205, 210, 225))
    # footer
    d.text((x0, band_bottom + 7), "THE WORLD — Thursday 26 November 2026",
           font=font(SANS, 12), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
