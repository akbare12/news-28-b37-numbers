#!/usr/bin/env python3
"""gen.py — render news-28 b37 front page (PIL, build-time only).
Merged design: Top-1 kevin architecture (01a2257a) + resep inti 27 Nov
(KPI strip, region pill bar, 3 lead cards with WHY IT MATTERS, briefs + map,
DATE CHECK left-out + not-yet, HOW SURE footer). Facts = Sat 28 Nov 2026 UTC.
Canvas 1024x1024. 35 stories total = 11 picture cards + 24 briefs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (17, 34, 58)          # #11223A top bar
MAST = (15, 23, 42)          # #0F172A masthead ink
CRIMSON = (153, 27, 27)      # #991B1B deck
GOLD = (230, 195, 107)       # #E6C36B gold date
REDCHK = (220, 38, 38)       # #DC2626 date-check border
INK = (17, 17, 17)
BODY = (34, 34, 34)
GREY = (110, 107, 100)
LINEC = (178, 170, 156)
BLUE = (31, 111, 178)
REDP = (192, 57, 43)
YELP = (176, 141, 13)
GRNP = (30, 132, 73)
MAPBG = (233, 231, 221)
LAND = (206, 192, 158)
LANDB = (188, 172, 136)
SKY = (206, 221, 224)
SEAG = (126, 166, 158)

FD = '/usr/share/fonts/truetype/'
F_SERIF = FD + 'liberation/LiberationSerif-Regular.ttf'
F_SERIFB = FD + 'liberation/LiberationSerif-Bold.ttf'
F_SERIFI = FD + 'liberation/LiberationSerif-Italic.ttf'
F_SERIFBI = FD + 'liberation/LiberationSerif-BoldItalic.ttf'
F_SANS = FD + 'liberation/LiberationSans-Regular.ttf'
F_SANSB = FD + 'liberation/LiberationSans-Bold.ttf'
F_SANSI = FD + 'liberation/LiberationSans-Italic.ttf'


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(d, x, y, s, f, fill, anchor='la'):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def pill(d, x, y, s, f, bg, fg=(255, 255, 255), pad=6, h=16):
    w = int(d.textlength(s, font=f)) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + pad, y + 1), s, font=f, fill=fg)
    return w


def badge_num(d, x, y, n, r=10):
    d.ellipse([x - r, y - r, x + r, y + r], fill=INK)
    f = F(F_SANSB, 12)
    d.text((x, y - 1), str(n), font=f, fill=(255, 255, 255), anchor='mm')


CERT = {'ON RECORD': BLUE, 'CLAIM': REDP, 'REPORTED': YELP, 'OFFICIAL': GRNP}

# ---------------- data: 35 stories ----------------
# (num, region, kind) — kind: lead / card / brief
REGIONS = [('East Asia', 4), ('South Asia', 2), ('Europe', 8), ('Oceania', 1),
           ('SE Asia', 2), ('Middle East', 4), ('North America', 6),
           ('S. Atlantic', 1), ('Latin America', 2), ('Africa', 4), ('Space', 1)]
REGION_COLOR = {'East Asia': (31, 111, 178), 'South Asia': (125, 60, 152),
                'Europe': (30, 132, 73), 'Oceania': (20, 143, 119),
                'SE Asia': (176, 141, 13), 'Middle East': (147, 81, 22),
                'North America': (46, 64, 83), 'S. Atlantic': (93, 109, 126),
                'Latin America': (192, 57, 43), 'Africa': (126, 81, 9),
                'Space': (44, 62, 80)}

KPIS = [('1,246', 'drones Russia claims downed'),
        ('10', 'dead, 110 hurt in Kunar blast'),
        ('53.7%', 'Chiang (KMT) wins Taipei'),
        ('1,000', 'migrants reach Crete in a day'),
        ('M5.0', 'LA quake, strongest in 12 yrs'),
        ('100th', "Macy's parade marches")]


def draw_top(d):
    # top utility bar 24px navy #11223A
    d.rectangle([0, 0, W, 24], fill=NAVY)
    f_top = F(F_SANSB, 11)
    txt(d, 8, 6, 'THE WORLD IN ONE DAY', f_top, (255, 255, 255))
    s1 = '35 STORIES \u00b7 11 REGIONS \u00b7 11 DRAWN SCENES \u00b7 '
    w1 = d.textlength(s1, font=f_top)
    txt(d, W - 8, 6, 'SAT 28 NOV 2026', f_top, GOLD, anchor='ra')
    txt(d, W - 8 - d.textlength('SAT 28 NOV 2026', font=f_top), 6, s1, f_top,
        (255, 255, 255), anchor='ra')
    # masthead ~66px bold serif #0F172A
    f_mast = F(F_SERIFB, 62)
    txt(d, W // 2, 26, 'Saturday 28 November 2026', f_mast, MAST, anchor='ma')
    # deck crimson italic, 3 teasers separated by middot
    f_deck = F(F_SERIFI, 16)
    txt(d, W // 2, 96,
        'Taiwan and Victoria vote \u00b7 a blast beside an Afghan school kills 10 \u00b7 Russia claims 1,246 drones downed',
        f_deck, CRIMSON, anchor='ma')
    # KPI strip — THE DAY IN NUMBERS
    f_klabel = F(F_SANSB, 10)
    txt(d, 8, 118, 'THE DAY IN NUMBERS', f_klabel, CRIMSON)
    d.line([8, 132, W - 8, 132], fill=LINEC, width=1)
    f_knum = F(F_SERIFB, 26)
    f_kcap = F(F_SANS, 9)
    cw = (W - 16) // 6
    for i, (num, cap) in enumerate(KPIS):
        x = 8 + i * cw
        txt(d, x + 4, 136, num, f_knum, NAVY)
        txt(d, x + 4, 162, cap, f_kcap, BODY)
        if i:
            d.line([x, 136, x, 172], fill=LINEC, width=1)
    d.line([8, 174, W - 8, 174], fill=INK, width=1)
    # region pill bar — counts sum to 35
    f_pill = F(F_SANSB, 10)
    x = 8
    txt(d, x, 181, 'REGIONS', F(F_SANSB, 10), INK)
    x += int(d.textlength('REGIONS', font=F(F_SANSB, 10))) + 10
    for name, cnt in REGIONS:
        w = pill(d, x, 179, '%s %d' % (name, cnt), f_pill, REGION_COLOR[name], h=18)
        x += w + 6
    # UTC timeline strip — 6 milestones
    d.line([8, 201, W - 8, 201], fill=INK, width=1)
    f_utcb = F(F_SANSB, 11)
    f_utcl = F(F_SANS, 11)
    txt(d, 8, 206, 'SATURDAY IN UTC', f_utcb, INK)
    items = [('\u224805:00', 'Kunar blast'), ('08:00', 'Taiwan polls close'),
             ('09:30', 'Victoria concession'), ('13:30', "Macy's parade"),
             ('17:30', 'LA quake'), ('20:00', 'Libertadores kick-off')]
    x = 150
    for t, lab in items:
        txt(d, x, 206, t, f_utcb, CRIMSON)
        x += int(d.textlength(t, font=f_utcb)) + 5
        txt(d, x, 206, lab, f_utcl, INK)
        x += int(d.textlength(lab, font=f_utcl)) + 22
    d.line([8, 222, W - 8, 222], fill=INK, width=1)


# ---------------- flat-vector scenes ----------------
def scene_taipei(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.45), (x + w * 0.55, y + h)], fill=(168, 190, 150))
    d.polygon([(x + w * 0.35, y + h), (x + w * 0.65, y + h * 0.35), (x + w, y + h)], fill=(146, 172, 132))
    # Taipei 101 — stacked tapering tiers
    cx, bw = x + w * 0.62, w * 0.16
    base = y + h
    for i in range(6):
        tw = bw * (1 - i * 0.11)
        th = h * 0.085
        ty = base - (i + 1) * th
        d.rectangle([cx - tw / 2, ty, cx + tw / 2, ty + th], fill=(64, 128, 128))
        d.rectangle([cx - tw / 2, ty, cx + tw / 2, ty + 2], fill=(40, 96, 96))
    d.rectangle([cx - 2, base - 6 * h * 0.085 - 10, cx + 2, base - 6 * h * 0.085], fill=(40, 96, 96))
    # jets
    for jx, jy, s in [(0.12, 0.18, 1.0), (0.28, 0.10, 0.8), (0.85, 0.14, 0.9)]:
        px, py = x + w * jx, y + h * jy
        d.polygon([(px, py), (px + 14 * s, py + 3 * s), (px + 2 * s, py + 6 * s)], fill=(60, 60, 70))
        d.polygon([(px + 4 * s, py + 1 * s), (px + 8 * s, py - 5 * s), (px + 10 * s, py + 1 * s)], fill=(60, 60, 70))
    # ballot box + VOTE
    bx, by = x + w * 0.10, y + h * 0.36
    d.rectangle([bx, by, bx + 34, by + 24], fill=(255, 255, 255), outline=INK)
    d.rectangle([bx + 4, by - 6, bx + 30, by], fill=CRIMSON)
    d.line([bx + 8, by + 12, bx + 14, by + 18, bx + 26, by + 6], fill=CRIMSON, width=3)
    f = F(F_SANSB, 9)
    txt(d, bx + 2, by + 26, 'VOTE', f, INK)


def scene_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 206, 190))
    d.polygon([(x, y + h), (x + w * 0.4, y + h * 0.3), (x + w * 0.8, y + h)], fill=(150, 158, 140))
    d.polygon([(x + w * 0.5, y + h), (x + w * 0.85, y + h * 0.2), (x + w, y + h)], fill=(132, 140, 124))
    cx, cy = x + w * 0.55, y + h * 0.38
    import math
    star = []
    for i in range(16):
        ang = math.pi * i / 8
        r = 26 if i % 2 == 0 else 12
        star.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(star, fill=(226, 122, 40))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 220, 120))
    for sx, sy, sr in [(0.30, 0.55, 9), (0.72, 0.60, 11), (0.85, 0.45, 7)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr], fill=(120, 118, 112))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 84))
    for sx, sy in [(0.1, 0.2), (0.3, 0.7), (0.5, 0.15), (0.7, 0.6), (0.9, 0.25)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
    # Kremlin-ish towers
    for tx, tw, th in [(0.08, 0.10, 0.55), (0.22, 0.12, 0.75), (0.38, 0.10, 0.5)]:
        d.rectangle([x + w * tx, y + h - h * th, x + w * (tx + tw), y + h], fill=(120, 90, 80))
        d.polygon([(x + w * tx, y + h - h * th), (x + w * (tx + tw / 2), y + h - h * th - 8),
                   (x + w * (tx + tw), y + h - h * th)], fill=(90, 60, 55))
    # drones + burst
    for dx, dy in [(0.62, 0.25), (0.78, 0.4), (0.88, 0.18)]:
        px, py = x + w * dx, y + h * dy
        d.line([px - 6, py, px + 6, py], fill=(255, 255, 255), width=2)
        d.line([px, py - 6, px, py + 6], fill=(255, 255, 255), width=2)
    cx, cy = x + w * 0.72, y + h * 0.3
    for r, c in [(12, (226, 122, 40)), (7, (255, 220, 120))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)


def scene_labor(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 214))
    d.rectangle([x + w * 0.30, y + h * 0.35, x + w * 0.70, y + h], fill=(190, 180, 160))
    d.polygon([(x + w * 0.26, y + h * 0.35), (x + w * 0.50, y + h * 0.12), (x + w * 0.74, y + h * 0.35)],
              fill=(150, 60, 50))
    for i in range(4):
        d.rectangle([x + w * (0.34 + i * 0.09), y + h * 0.55, x + w * (0.40 + i * 0.09), y + h * 0.85],
                    fill=(240, 236, 224))
    d.rectangle([x + w * 0.78, y + h * 0.55, x + w * 0.78 + 18, y + h * 0.55 + 13], fill=(255, 255, 255), outline=INK)
    d.line([x + w * 0.78 + 4, y + h * 0.55 + 7, x + w * 0.78 + 8, y + h * 0.55 + 11, x + w * 0.78 + 15, y + h * 0.55 + 3],
           fill=GRNP, width=2)


def scene_sea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(190, 214, 222))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(52, 110, 150))
    for i in range(3):
        d.arc([x + w * (0.05 + i * 0.32), y + h * 0.62, x + w * (0.25 + i * 0.32), y + h * 0.82],
              200, 340, fill=(255, 255, 255), width=2)
    # boat
    d.polygon([(x + w * 0.30, y + h * 0.42), (x + w * 0.62, y + h * 0.42),
               (x + w * 0.56, y + h * 0.58), (x + w * 0.36, y + h * 0.58)], fill=(120, 70, 50))
    d.rectangle([x + w * 0.44, y + h * 0.22, x + w * 0.47, y + h * 0.42], fill=(90, 60, 50))
    # lifebuoy
    cx, cy = x + w * 0.82, y + h * 0.72
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(240, 120, 40))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(52, 110, 150))


def scene_wedding(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 220, 206))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.4), (x + w * 0.7, y + h)], fill=(150, 170, 140))
    d.rectangle([x + w * 0.42, y + h * 0.45, x + w * 0.62, y + h], fill=(245, 240, 228), outline=INK)
    d.polygon([(x + w * 0.40, y + h * 0.45), (x + w * 0.52, y + h * 0.28), (x + w * 0.64, y + h * 0.45)],
              fill=(180, 60, 50))
    for sx, sy, sr in [(0.72, 0.30, 10), (0.82, 0.42, 13), (0.68, 0.48, 8)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr], fill=(140, 138, 130))


def scene_unity(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 200))
    # two flags
    for fx, c in [(0.28, (40, 90, 160)), (0.62, (200, 200, 200))]:
        d.rectangle([x + w * fx, y + h * 0.18, x + w * fx + 2, y + h * 0.85], fill=INK)
        d.polygon([(x + w * fx + 2, y + h * 0.18), (x + w * fx + 26, y + h * 0.26), (x + w * fx + 2, y + h * 0.36)],
                  fill=c)
    # handshake: two overlapping circles + clasp
    d.ellipse([x + w * 0.38, y + h * 0.55, x + w * 0.52, y + h * 0.75], fill=(222, 180, 140))
    d.ellipse([x + w * 0.50, y + h * 0.55, x + w * 0.64, y + h * 0.75], fill=(200, 160, 120))
    d.rectangle([x + w * 0.44, y + h * 0.62, x + w * 0.58, y + h * 0.68], fill=(240, 220, 190))


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(216, 208, 192))
    for bx, bw, bh in [(0.04, 0.12, 0.6), (0.18, 0.10, 0.8), (0.30, 0.14, 0.55), (0.46, 0.10, 0.7)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(90, 100, 110))
    # crack
    d.line([(x + w * 0.62, y), (x + w * 0.58, y + h * 0.35), (x + w * 0.64, y + h * 0.6),
            (x + w * 0.58, y + h)], fill=INK, width=2)
    # seismograph wave
    pts = []
    for i in range(30):
        px = x + w * (0.66 + i * 0.011)
        py = y + h * (0.5 + (0.28 if i % 6 == 3 else (-0.22 if i % 6 == 0 else 0.02)))
        pts.append((px, py))
    d.line(pts, fill=REDP, width=2)


def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 210, 226))
    for bx, bw, bh in [(0.02, 0.14, 0.7), (0.18, 0.12, 0.85), (0.32, 0.13, 0.6)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(110, 120, 135))
    # big balloon
    d.ellipse([x + w * 0.55, y + h * 0.12, x + w * 0.85, y + h * 0.62], fill=(220, 90, 70))
    d.ellipse([x + w * 0.63, y + h * 0.22, x + w * 0.77, y + h * 0.52], fill=(240, 150, 120))
    for cx, cy, c in [(0.5, 0.75, (240, 200, 60)), (0.9, 0.7, (60, 140, 200)), (0.42, 0.2, (240, 200, 60))]:
        d.ellipse([x + w * cx - 2, y + h * cy - 2, x + w * cx + 2, y + h * cy + 2], fill=c)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.5], fill=(190, 214, 222))
    d.rectangle([x, y + h * 0.5, x + w, y + h], fill=(52, 110, 150))
    # oil rig
    d.rectangle([x + w * 0.30, y + h * 0.42, x + w * 0.62, y + h * 0.52], fill=(200, 140, 60))
    d.line([(x + w * 0.36, y + h * 0.42), (x + w * 0.44, y + h * 0.12)], fill=(140, 90, 40), width=3)
    d.line([(x + w * 0.56, y + h * 0.42), (x + w * 0.48, y + h * 0.12)], fill=(140, 90, 40), width=3)
    d.line([(x + w * 0.44, y + h * 0.12), (x + w * 0.48, y + h * 0.12)], fill=(140, 90, 40), width=3)
    # gavel
    d.rectangle([x + w * 0.72, y + h * 0.30, x + w * 0.72 + 16, y + h * 0.30 + 7], fill=(120, 80, 50))
    d.line([(x + w * 0.80, y + h * 0.37), (x + w * 0.86, y + h * 0.60)], fill=(120, 80, 50), width=3)


def scene_final(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(86, 158, 96))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(70, 140, 82))
    for gx in (0.08, 0.78):
        d.line([(x + w * gx, y + h * 0.15), (x + w * gx, y + h * 0.75)], fill=(255, 255, 255), width=3)
        d.line([(x + w * gx, y + h * 0.15), (x + w * (gx + 0.14), y + h * 0.15)], fill=(255, 255, 255), width=3)
    cx, cy = x + w * 0.5, y + h * 0.55
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255), outline=INK)
    d.polygon([(cx, cy - 4), (cx + 4, cy), (cx, cy + 4), (cx - 4, cy)], fill=INK)


SCENES = {1: scene_taipei, 2: scene_blast, 3: scene_drones, 4: scene_labor,
          5: scene_sea, 6: scene_wedding, 7: scene_unity, 8: scene_quake,
          9: scene_parade, 10: scene_court, 11: scene_final}

# world map: rough continent polygons in [0,1] coords
CONTINENTS = [
    [(0.03, 0.18), (0.10, 0.08), (0.20, 0.10), (0.26, 0.20), (0.22, 0.30), (0.14, 0.34), (0.06, 0.28)],
    [(0.24, 0.42), (0.30, 0.40), (0.34, 0.48), (0.30, 0.62), (0.26, 0.58)],
    [(0.46, 0.12), (0.52, 0.08), (0.56, 0.14), (0.52, 0.20), (0.47, 0.18)],
    [(0.46, 0.30), (0.54, 0.28), (0.58, 0.36), (0.55, 0.52), (0.50, 0.56), (0.47, 0.42)],
    [(0.56, 0.10), (0.68, 0.06), (0.82, 0.08), (0.92, 0.16), (0.88, 0.26), (0.76, 0.30), (0.66, 0.26), (0.58, 0.20)],
    [(0.74, 0.34), (0.78, 0.32), (0.79, 0.36), (0.75, 0.38)],
    [(0.80, 0.55), (0.90, 0.52), (0.94, 0.60), (0.88, 0.68), (0.81, 0.63)],
]
PINS = {1: (0.86, 0.30), 2: (0.68, 0.24), 3: (0.55, 0.12), 4: (0.90, 0.66),
        5: (0.52, 0.20), 6: (0.78, 0.30), 7: (0.57, 0.22), 8: (0.08, 0.24),
        9: (0.20, 0.22), 10: (0.34, 0.74), 11: (0.27, 0.56)}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=MAPBG, outline=LINEC)
    for poly in CONTINENTS:
        pts = [(x + px * w, y + py * h) for px, py in poly]
        d.polygon(pts, fill=LAND, outline=LANDB)
    f = F(F_SANSB, 9)
    for n, (fx, fy) in PINS.items():
        px, py = x + fx * w, y + fy * h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=INK)
        d.text((px, py - 1), str(n), font=f, fill=(255, 255, 255), anchor='mm')


# ---------------- cards ----------------
# (num, region, tag, cert, headline, summary_lines, why, source)
LEADS = [
    (1, 'TAIPEI \u00b7 EAST ASIA \u00b7 ELECTION', 'LOCAL VOTE', 'ON RECORD',
     'KMT keeps Taipei and 11 posts; DPP doubles to 10',
     ['22 cities and counties, unofficial count.',
      'Chiang 53.7%, Shen 45.7%. KMT 11, Indep. 1, DPP 10.'],
     'A DPP pickup in Taichung puts the ruling party ahead.',
     '08:00 UTC polls close \u00b7 Focus Taiwan/CNA \u00b7 AP \u00b7 Reuters'),
    (2, 'SOUTH ASIA \u00b7 Asadabad, Kunar', 'SCHOOL BLAST', 'ON RECORD',
     'Blast beside an Afghan school kills 10',
     ['10 dead, 110 hurt, Interior Ministry count.',
      'Explosives store blew up, officials say.'],
     "110 hurt strains Kunar's clinics; stored explosives face scrutiny.",
     '\u224805:00 UTC \u00b7 Al Jazeera \u00b7 UPI \u00b7 AFP'),
    (3, 'EUROPE \u00b7 Moscow', 'DRONE CLAIM', 'CLAIM',
     'Russia says it downed 1,246 Ukrainian drones',
     ['1,246 overnight, defence ministry says.',
      'Unverified: 400+ aimed at Moscow.'],
     'If true, the largest single-night drone claim of the war.',
     '\u224805:00 UTC \u00b7 Reuters \u00b7 Globe and Mail'),
]

CARDS = [
    (4, 'OCEANIA \u00b7 Melbourne', 'LABOR OUT', 'ON RECORD',
     "Victoria's Coalition ends 12 years of Labor rule",
     ['12 years of Labor government end.',
      'Labor concedes; Wilson to be premier.'],
     '09:30 UTC concession \u00b7 ABC \u00b7 Guardian'),
    (5, 'EUROPE \u00b7 Crete, Greece', 'SEA RESCUES', 'ON RECORD',
     'About 1,000 migrants reach Crete in one day',
     ['About 1,000 landed in a day, coast guard.',
      '2 dead, 41 rescued off Gavdos islet.'],
     'Sat \u00b7 Reuters \u00b7 AP'),
    (6, 'SE ASIA \u00b7 Moe Bye', 'WEDDING HIT', 'REPORTED',
     'Myanmar wedding air strike: 21 dead, group says',
     ['21 dead incl. 5 children, rights group.',
      'Army bombs, witnesses told AFP.'],
     '\u224812:00 UTC \u00b7 AFP \u00b7 Al Jazeera'),
    (7, 'MIDDLE EAST \u00b7 Jerusalem', 'UNITY OFFER', 'ON RECORD',
     'Netanyahu offers rival Eisenkot first turn as PM',
     ['Rotation deal offered; no answer yet.',
      'Eisenkot holds the mandate to 6 Dec.'],
     '\u224818:00 UTC \u00b7 Times of Israel \u00b7 Haaretz'),
    (8, 'NORTH AMERICA \u00b7 Los Angeles', 'M5.0 QUAKE', 'OFFICIAL',
     'M5.0 quake shakes Los Angeles; no injuries',
     ['M5.0 strongest there in 12 years, USGS.',
      'Off Manhattan Beach; 40+ aftershocks.'],
     '17:30 UTC \u00b7 USGS \u00b7 NBC \u00b7 CBS LA'),
    (9, 'NORTH AMERICA \u00b7 New York', '100th PARADE', 'ON RECORD',
     "Macy's 100th parade marches, 2 days late",
     ["First weather postponement, Macy's says.",
      'A storm put it off 2 days, from Thursday.'],
     '13:30 UTC \u00b7 CBS New York \u00b7 ABC News \u00b7 CNN'),
    (10, 'S. ATLANTIC \u00b7 Falklands', 'SEA COURT', 'OFFICIAL',
     'Sea court rejects Argentina bid to halt Falklands oil',
     ['18\u20133 vote of judges, ITLOS, Hamburg.',
      'Sea Lion oil drilling can go ahead.'],
     'Sat \u00b7 CNN \u00b7 BBC'),
    (11, 'LATIN AMERICA \u00b7 Montevideo', 'FINAL', 'OFFICIAL',
     'Palmeiras beat Estudiantes 1\u20130 to win the Libertadores',
     ['4th title. Ram\u00f3n Sosa header, minute 52.',
      'Final in Montevideo ends 1\u20130.'],
     '20:00 UTC kick-off \u00b7 FIFA.com'),
]


def draw_lead(d, x, y, w, h, num, region, tag, cert, headline, summary, why, source):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINEC)
    sh = 88
    SCENES[num](d, x + 1, y + 1, w - 2, sh)
    badge_num(d, x + 14, y + 14, num, r=11)
    f_tag = F(F_SANSB, 10)
    tw = int(d.textlength(tag, font=f_tag)) + 12
    d.rounded_rectangle([x + w - tw - 8, y + 8, x + w - 8, y + 24], radius=8, fill=NAVY)
    d.text((x + w - tw - 8 + 6, y + 9), tag, font=f_tag, fill=(255, 255, 255))
    f_cert = F(F_SANSB, 10)
    pill(d, x + 8, y + sh - 22, cert, f_cert, CERT[cert], h=16)
    f_reg = F(F_SANSB, 10)
    txt(d, x + 8, y + sh + 7, region, f_reg, CRIMSON)
    f_head = F(F_SERIFB, 17)
    lines = wrap(d, headline, f_head, w - 16)
    yy = y + sh + 19
    for ln in lines[:2]:
        txt(d, x + 8, yy, ln, f_head, INK)
        yy += 19
    f_sum = F(F_SANS, 11)
    for ln in summary:
        txt(d, x + 8, yy, ln, f_sum, BODY)
        yy += 13
    yy += 4
    f_why = F(F_SANSB, 9)
    txt(d, x + 8, yy, 'WHY IT MATTERS', f_why, CRIMSON)
    yy += 12
    f_whyt = F(F_SANS, 10)
    for ln in wrap(d, why, f_whyt, w - 16)[:2]:
        txt(d, x + 8, yy, ln, f_whyt, BODY)
        yy += 12
    f_src = F(F_SANS, 9)
    txt(d, x + 8, y + h - 14, source, f_src, GREY)


def draw_card(d, x, y, w, h, num, region, tag, cert, headline, summary, source):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINEC)
    f_pill = F(F_SANSB, 9)
    badge_num(d, x + 12, y + 12, num, r=10)
    cx = x + 26
    cx += pill(d, cx, y + 4, cert, f_pill, CERT[cert], h=16) + 4
    tw = int(d.textlength(tag, font=f_pill)) + 12
    d.rounded_rectangle([x + w - tw - 6, y + 4, x + w - 6, y + 20], radius=8, fill=NAVY)
    d.text((x + w - tw - 6 + 6, y + 5), tag, font=f_pill, fill=(255, 255, 255))
    sh = 42
    SCENES[num](d, x + 1, y + 23, w - 2, sh)
    f_reg = F(F_SANSB, 9)
    txt(d, x + 8, y + 69, region, f_reg, CRIMSON)
    f_head = F(F_SERIFB, 14)
    lines = wrap(d, headline, f_head, w - 16)
    yy = y + 81
    for ln in lines[:2]:
        txt(d, x + 8, yy, ln, f_head, INK)
        yy += 15
    f_sum = F(F_SANS, 11)
    for ln in summary:
        txt(d, x + 8, yy, ln, f_sum, BODY)
        yy += 12
    f_src = F(F_SANS, 9)
    txt(d, x + 8, y + h - 12, source, f_src, GREY)


def draw_rows(d):
    # Row 1 — 3 lead cards, y 226–442
    lw = (W - 16 - 16) // 3
    for i, lead in enumerate(LEADS):
        draw_lead(d, 8 + i * (lw + 8), 226, lw, 216, *lead)
    # Row 2 — cards 4–7, y 446–590
    cw = (W - 16 - 24) // 4
    for i, card in enumerate(CARDS[:4]):
        draw_card(d, 8 + i * (cw + 8), 446, cw, 144, *card)
    # Row 3 — cards 8–11, y 594–738
    for i, card in enumerate(CARDS[4:]):
        draw_card(d, 8 + i * (cw + 8), 594, cw, 144, *card)


# ---------------- briefs + map / date check / footer ----------------
BRIEFS = [
    (12, 'Kamchatka Deep M6.7 quake, no damage', 'USGS'),
    (13, 'Albania Student protest turns violent; 30+ hurt', 'AP'),
    (14, 'Kyiv Holodomor famine day marked', 'Presidency'),
    (15, 'Kyiv Russian drones kill 1, hurt 5', 'Ukrinform, UNN'),
    (16, 'Bryansk Russia says drone hit bus; 9 hurt', 'Reuters'),
    (17, 'Saudi Arabia Says Houthi missile downed', 'Reuters'),
    (18, 'West Bank Settler attacks wound 6', 'Anadolu'),
    (19, 'Paris 8 nations urge a Palestinian vote', 'France 24'),
    (20, 'Saly, Senegal Beach soccer Africa Cup opens', 'CAF'),
    (21, 'New Delhi WHO urges measles action', 'WHO'),
    (22, 'Virginia 51 measles cases since October', 'Free Press'),
    (23, 'Wyoming Up to 18 inches of snow forecast', 'NWS'),
    (24, 'Kazakhstan Cyclone brings snow', 'Kazhydromet'),
    (25, 'Peru, Ecuador El Ni\u00f1o rains bring floods', 'AP'),
    (26, 'Honduras Bus crash kills at least 8', 'La Prensa'),
    (27, 'DR Congo Families flee army\u2013M23 clashes', 'SABC'),
    (28, 'Algiers Algeria holds local elections', 'APS'),
    (29, 'Nigeria Voting machines tested', 'Daily News Egypt'),
    (30, 'Sarawak State poll nominations close', 'Bernama'),
    (31, "Tiangong China's space station crews hand over", 'CMSA via Xinhua'),
    (32, 'Atlanta Braves sign pitcher Mahle for $40m', 'Braves'),
    (33, 'Qatar George Russell takes F1 pole', 'F1'),
    (34, 'Tokyo Malinin wins NHK Trophy skating', 'AP'),
    (35, 'London All Blacks beat England 26\u20138', 'NZ Herald'),
]

BRIEF_REGION = {12: 'East Asia', 13: 'Europe', 14: 'Europe', 15: 'Europe',
                16: 'Europe', 17: 'Middle East', 18: 'Middle East', 19: 'Europe',
                20: 'Africa', 21: 'South Asia', 22: 'North America',
                23: 'North America', 24: 'East Asia', 25: 'Latin America',
                26: 'North America', 27: 'Africa', 28: 'Africa', 29: 'Africa',
                30: 'SE Asia', 31: 'Space', 32: 'North America',
                33: 'Middle East', 34: 'East Asia', 35: 'Europe'}
LEAD_REGION = {1: 'East Asia', 2: 'South Asia', 3: 'Europe'}
CARD_REGION = {4: 'Oceania', 5: 'Europe', 6: 'SE Asia', 7: 'Middle East',
               8: 'North America', 9: 'North America', 10: 'S. Atlantic',
               11: 'Latin America'}


def gate_counts():
    from collections import Counter
    c = Counter()
    for n, r in LEAD_REGION.items():
        c[r] += 1
    for n, r in CARD_REGION.items():
        c[r] += 1
    for n, r in BRIEF_REGION.items():
        c[r] += 1
    total = sum(c.values())
    assert total == 35, 'total stories %d != 35' % total
    for name, cnt in REGIONS:
        assert c[name] == cnt, 'region %s: %d != %d' % (name, c[name], cnt)
    assert len(BRIEFS) == 24 and len(LEADS) + len(CARDS) == 11
    return total


def draw_briefs_map(d):
    y0 = 742
    f_h = F(F_SERIFB, 15)
    txt(d, 8, y0, 'ALSO ON SATURDAY 28 NOVEMBER', f_h, CRIMSON)
    f_hs = F(F_SANS, 10)
    txt(d, 8, y0 + 20, '24 more stories, each with its source', f_hs, BODY)
    d.line([8, y0 + 34, 652, y0 + 34], fill=INK, width=1)
    f_b = F(F_SANS, 10)
    f_bn = F(F_SANSB, 10)
    f_bs = F(F_SANS, 9)
    colw = 212
    for i, (n, head, src) in enumerate(BRIEFS):
        col, row = divmod(i, 8)
        bx = 8 + col * (colw + 6)
        by = y0 + 38 + row * 16
        sw = d.textlength(src, font=f_bs)
        max_hw = colw - 22 - int(sw) - 8
        htxt = head
        while htxt and d.textlength(htxt, font=f_b) > max_hw:
            htxt = htxt[:-1]
        if htxt != head:
            htxt = htxt.rstrip()[:-1] + '\u2026' if len(htxt) > 1 else head[:10] + '\u2026'
        txt(d, bx, by, str(n), f_bn, INK)
        txt(d, bx + 22, by, htxt, f_b, BODY)
        txt(d, bx + colw - sw, by, src, f_bs, GREY)
    # map panel
    mx, my, mw = 668, y0, W - 8 - 668
    f_mh = F(F_SANSB, 12)
    txt(d, mx, y0, 'WHERE IT HAPPENED', f_mh, INK)
    f_ms = F(F_SANS, 10)
    txt(d, mx + mw, y0, 'pins = picture numbers', f_ms, GREY, anchor='ra')
    draw_map(d, mx, y0 + 20, mw, 108)
    f_lg = F(F_SANS, 10)
    rows = [['1 Taipei', '2 Kunar', '3 Moscow', '4 Melbourne'],
            ['5 Crete', '6 Moe Bye', '7 Jerusalem', '8 Los Angeles'],
            ['9 New York', '10 Falklands', '11 Montevideo', '']]
    yy = y0 + 134
    for r in rows:
        xx = mx
        for item in r:
            if not item:
                continue
            txt(d, xx, yy, item, f_lg, BODY)
            xx += int(d.textlength(item, font=f_lg)) + 14
        yy += 14


def draw_datecheck_footer(d):
    y0 = 922
    d.rectangle([8, y0, W - 8, y0 + 58], outline=REDCHK, width=2)
    f_dc = F(F_SANSB, 11)
    txt(d, 16, y0 + 6, 'DATE CHECK', f_dc, REDCHK)
    f_dt = F(F_SANS, 11)
    t1 = ("Left out, from an earlier day: Uganda Ebola trial (Fri 27) \u00b7 Black Friday (Fri 27) \u00b7 "
          "US bank failure (Fri 27) \u00b7 Nizhyn strike (Fri 27) \u00b7 Kenya cult verdict (Fri 27) \u00b7 "
          "German budget (Fri 27) \u00b7 MSF Gaza strike (Fri 27) \u00b7 Pacific Archer (Thu 26) \u00b7 "
          "COP31 collapse (Sun 22).")
    t2 = 'Not yet happened: Spain votes (Sun 29).'
    yy = y0 + 6
    for ln in wrap(d, t1, f_dt, W - 32 - 92):
        txt(d, 108, yy, ln, f_dt, BODY)
        yy += 13
    txt(d, 108, yy, t2, f_dt, BODY)
    # footer — HOW SURE legend + disclaimer
    yf = 988
    f_fh = F(F_SANSB, 10)
    txt(d, 8, yf, 'HOW SURE', f_fh, INK)
    x = 8 + int(d.textlength('HOW SURE', font=f_fh)) + 10
    f_fl = F(F_SANS, 9)
    for cert, expl in [('OFFICIAL', "an authority's word"), ('ON RECORD', '2+ outlets'),
                       ('REPORTED', 'witnesses or one outlet'), ('CLAIM', 'one side, unverified')]:
        x += pill(d, x, yf - 2, cert, F(F_SANSB, 9), CERT[cert], h=14) + 4
        txt(d, x, yf, expl, f_fl, BODY)
        x += int(d.textlength(expl, font=f_fl)) + 12
    f_fd = F(F_SANS, 9)
    txt(d, 8, yf + 16, 'All 35 stories: Saturday 28 November 2026, UTC. Drawn scenes, not photos.',
        f_fd, GREY)


def main():
    total = gate_counts()
    print('gate: total stories =', total, '| leads', len(LEADS), '| cards', len(CARDS),
          '| briefs', len(BRIEFS))
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    draw_top(d)
    draw_rows(d)
    draw_briefs_map(d)
    draw_datecheck_footer(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png')
    im.save(out, 'PNG', optimize=True)
    print('saved', out, im.size, os.path.getsize(out), 'bytes')
    prev = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview_300.png')
    im.resize((300, 300), Image.LANCZOS).save(prev, 'PNG', optimize=True)
    print('saved', prev, os.path.getsize(prev), 'bytes')


if __name__ == '__main__':
    main()
