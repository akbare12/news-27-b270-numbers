# gen.py — news-image-20261127, akun b270, varian Trio A (numbers)
# Front page koran 1024x1024: 36 cerita, 5 region. Render build-time (PIL).
# Trio A: 1) Drone 155 -> 2) Zelenskyy BBC -> 3) KTT EU gagal.
# Layout: judul tanggal raksasa, strip 6 angka, bar region, strip UTC,
# 3 hero sejajar, band angka navy DI BAWAH hero, grid kartu 4x3,
# ALSO kiri + peta pin kanan-bawah, DATE CHECK Set 1, HOW SURE, footer.
# SEMUA fakta dari KANON-20261127.md. Semua teks Inggris.
import hashlib
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 24
CW = W - 2 * M
CREAM = (246, 239, 221)
INK = (27, 27, 27)
NAVY = (20, 38, 76)
RED = (179, 39, 30)
GOLD = (196, 154, 60)
GOLDD = (154, 123, 30)
TAN = (216, 193, 147)
SEA = (201, 216, 218)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu"]


def font(kind, size):
    names = {
        "serif_b": ["DejaVuSerif-Bold.ttf"],
        "serif": ["DejaVuSerif.ttf"],
        "sans_b": ["DejaVuSans-Bold.ttf"],
        "sans": ["DejaVuSans.ttf"],
    }[kind]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def cx(d, text, fnt, y, fill, x0, x1):
    tw = d.textlength(text, font=fnt)
    d.text((x0 + (x1 - x0 - tw) / 2, y), text, font=fnt, fill=fill)


# ---- DATA: 36 cerita (3 hero + 12 kartu + 21 ALSO) ----
# badge: C=confirmed, R=reported, CL=claim, O=official (on the record)
HEROES = [
    dict(n=1, region="EUROPE", badge="C", source="Kyiv Post", scene="drones",
         pin=(30.5, 50.4), city="Kyiv",
         head="155 DRONES HIT UKRAINE OVERNIGHT",
         deck="155 drones, incl. 83 jet Shaheds, hit energy and rail in 9 regions. Power exports halted.",
         why="WHY IT MATTERS: Kyiv's grid is the target again — and winter is coming."),
    dict(n=2, region="EUROPE", badge="C", source="BBC", scene="mic",
         pin=(-0.1, 51.5), city="London",
         head="ZELENSKYY: PUTIN AS 'FRIEND' IS LIKE BEFRIENDING HITLER",
         deck="BBC interview: calling Putin a friend is 'like befriending Hitler', Zelenskyy says.",
         why="WHY IT MATTERS: The sharpest line of the day, Kyiv to Washington, on record."),
    dict(n=3, region="EUROPE", badge="C", source="AP", scene="eu",
         pin=(4.35, 50.85), city="Brussels",
         head="EU SUMMIT ENDS WITH NO DEAL ON \u20ac45BN",
         deck="After 12+ hours in Brussels, leaders fail to agree the budget and \u20ac45bn Ukraine loan.",
         why="WHY IT MATTERS: Europe's Ukraine funding splits the bloc; next try 17-18 Dec."),
]

CARDS = [
    dict(n=4, region="ASIA-PACIFIC", badge="O", source="RNZ", scene="nz",
         pin=(174.8, -41.3), city="Wellington",
         head="NEW ZEALAND HUNG AT 65-65",
         deck="Official count: National bloc 65, other bloc 65 of 130. 66 to govern."),
    dict(n=5, region="MIDDLE EAST", badge="R", source="OpenChronicle", scene="sea",
         pin=(56.5, 26.5), city="Hormuz",
         head="BRENT $97.71 ON HORMUZ JITTERS",
         deck="Tanker incident rattles supply fears; IRGC says it turned back a US F-16."),
    dict(n=6, region="ASIA-PACIFIC", badge="C", source="Brief Daily", scene="chart",
         pin=(121.5, 31.2), city="Shanghai",
         head="CHINA STOCKS JUMP +4.2%",
         deck="Biggest surge in two years as Shanghai rallies hard."),
    dict(n=7, region="AMERICAS", badge="R", source="Brief Daily", scene="storm",
         pin=(-74.0, 40.7), city="New York",
         head="STORM CUTS POWER TO ~1M IN US",
         deck="US East Coast outages and flight delays after Thursday's storm."),
    dict(n=8, region="ASIA-PACIFIC", badge="R", source="Brief Daily", scene="chip",
         pin=(116.4, 39.9), city="Beijing",
         head="NVIDIA BLACKWELL CHIPS IN CHINA",
         deck="Top Blackwell chips surface at a firm under US investigation."),
    dict(n=9, region="AFRICA", badge="C", source="Brief Daily", scene="virus",
         pin=(15.3, -4.3), city="Kinshasa",
         head="EBOLA IN CONGO PASSES 12,000 CASES",
         deck="5,904 dead as the outbreak crosses 12,000 cases."),
    dict(n=10, region="MIDDLE EAST", badge="C", source="Digest", scene="flags",
         pin=(32.9, 39.9), city="Ankara",
         head="ERDOGAN SIGNS MECCA DEFENCE PACT",
         deck="Turkiye-Pakistan-Saudi pact: an attack on one is an attack on all."),
    dict(n=11, region="MIDDLE EAST", badge="R", source="Brief Daily", scene="flame",
         pin=(42.5, 16.9), city="Jazan",
         head="HOUTHI STRIKE HITS ARAMCO PLANT",
         deck="Thu 26 Nov: Jazan refinery hit; 1 Nepali worker killed, plant halted."),
    dict(n=12, region="MIDDLE EAST", badge="R", source="Brief Daily", scene="city",
         pin=(34.5, 31.5), city="Gaza",
         head="GAZA STRIKES KILL 10 ON THU 26 NOV",
         deck="Thu 26 Nov: hospital officials report 10 killed; Hamas weighs reply."),
    dict(n=13, region="EUROPE", badge="R", source="Wire", scene="radar",
         pin=(24.1, 56.9), city="Riga",
         head="MYSTERY DRONE ENTERS LATVIA",
         deck="NATO jets scrambled after an unknown drone crosses at dawn."),
    dict(n=14, region="EUROPE", badge="R", source="Wire", scene="factory",
         pin=(37.6, 54.2), city="Tula",
         head="UKRAINE HITS ROCKET-FUEL PLANT",
         deck="Drones strike a synthetic-rubber plant and thermal station, Tula."),
    dict(n=15, region="EUROPE", badge="R", source="Wire", scene="blackout",
         pin=(33.5, 44.6), city="Sevastopol",
         head="CRIMEA BLACKOUT: SEVASTOPOL DARK",
         deck="Major outage hits Sevastopol; curbs may last up to 10 days."),
]

# ALSO 16-36: tiap item 1 baris (<=50 karakter), cerita berbeda tiap item.
ALSO = [
    (16, "EUROPE", "R", "2,000 migrants reach Canary Islands in 24h"),
    (17, "EUROPE", "C", "Russian sabotage in Europe up 16% (IISS)"),
    (18, "EUROPE", "R", "Ukraine hits Marinovka airfield, Volgograd"),
    (19, "EUROPE", "R", "Ukraine hits Subkhankulovo, Bashkortostan"),
    (20, "EUROPE", "R", "~80,000 US troops to stay in Europe"),
    (21, "EUROPE", "R", "Poland weighs no-fly zone on Ukraine border"),
    (22, "AMERICAS", "R", "Trump softens joint NATO statement"),
    (23, "AMERICAS", "R", "US cyber intrusion involves Air Force"),
    (24, "AMERICAS", "R", "3 NFL Thanksgiving games end in final seconds"),
    (25, "EUROPE", "C", "Pablo Hernandez de Cos named next ECB chief"),
    (26, "ASIA-PACIFIC", "O", "Opportunity (7) kingmaker as NZ blocs tie"),
    (27, "EUROPE", "C", "Fico: 'we've done enough,' Slovakia refuses"),
    (28, "EUROPE", "C", "Macron: no budget reopening after 31 Dec"),
    (29, "EUROPE", "C", "Zelenskyy: air-defence deliveries too slow"),
    (30, "EUROPE", "C", "\u20ac45bn split: \u20ac25bn defence + \u20ac20bn budget"),
    (31, "EUROPE", "C", "110 of 155 drones downed; 27 sites hit"),
    (32, "ASIA-PACIFIC", "O", "Labour wins NZ party vote 29.88% v 28.35%"),
    (33, "ASIA-PACIFIC", "O", "Wairarapa flips to Labour by 81 votes"),
    (34, "EUROPE", "C", "Zelenskyy warns of more grid strikes"),
    (35, "ASIA-PACIFIC", "O", "Hamilton East flips by 173 votes"),
    (36, "EUROPE", "C", "1 killed in Zaporizhzhia; 9 regions hit"),
]

STRIP6 = [("155", "DRONES"), ("83", "JET SHAHEDS"), ("\u20ac45BN", "NO DEAL"),
          ("65-65", "NZ TIE"), ("+4.2%", "CHINA STOCKS"), ("$97.71", "BRENT")]
NAVY6 = [("110", "DOWNED"), ("27", "SITES HIT"), ("24/27", "BACK LOAN"),
         ("66", "TO GOVERN"), ("12,000", "EBOLA CASES"), ("2,000", "CANARY ARRIVALS")]
REGION_COLORS = {"EUROPE": NAVY, "MIDDLE EAST": RED, "ASIA-PACIFIC": GOLDD,
                 "AFRICA": (46, 107, 52), "AMERICAS": (20, 101, 95)}

DATE_EXCLUDED = ("Hormuz IRGC claim 25-26 Nov \u00b7 Ras Tanura 25 Nov \u00b7 "
                 "Trump tariffs 25 Nov \u00b7 Macy's 100th 25 Nov \u00b7 "
                 "COP31 22 Nov \u00b7 Starmind 25 Nov")
DATE_NOTYET = "COP31 final vote \u00b7 NZ government formation \u00b7 EU summit 17-18 Dec"
UTC_STRIP = "01:00  NZ OFFICIAL COUNT (14:00 NZDT)"


# ---- SCENES: ilustrasi digambar (bukan foto) per kartu/hero ----
def scene_drones(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(14, 27, 51))
    r = random.Random(11)
    for _ in range(26):
        sx, sy = r.randint(x0 + 4, x1 - 4), r.randint(y0 + 4, y1 - 30)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    for i, dx in enumerate([0.12, 0.30, 0.48, 0.66, 0.84]):
        px, py = x0 + int((x1 - x0) * dx), y0 + 18 + (i % 2) * 16
        d.polygon([(px - 9, py), (px + 9, py), (px, py + 6)], fill=(40, 40, 40))
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    for bx in (0.22, 0.58, 0.82):
        bx0 = x0 + int((x1 - x0) * bx)
        d.ellipse([bx0 - 12, y1 - 20, bx0 + 12, y1 - 2], fill=(232, 120, 30))
        d.ellipse([bx0 - 6, y1 - 14, bx0 + 6, y1 - 4], fill=(250, 200, 90))


def scene_mic(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=NAVY)
    d.rectangle([x0, y0, (x0 + x1) // 2, y1], fill=(30, 52, 96))
    mx, my = (x0 + x1) // 2, y0 + 34
    d.rounded_rectangle([mx - 13, my - 22, mx + 13, my + 8], radius=12, fill=(230, 230, 220))
    for i in range(3):
        d.line([mx - 10 + i * 10, my - 16, mx - 10 + i * 10, my + 2], fill=NAVY, width=2)
    d.line([mx, my + 8, mx, my + 22], fill=(230, 230, 220), width=4)
    d.line([mx - 12, my + 26, mx + 12, my + 26], fill=(230, 230, 220), width=4)
    q = font("serif_b", 34)
    d.text((x0 + 8, y0 + 2), "\u201c", font=q, fill=GOLD)
    d.text((x1 - 26, y1 - 38), "\u201d", font=q, fill=GOLD)


def scene_eu(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(32, 64, 140))
    import math
    cx0, cy0 = (x0 + x1) // 2, y0 + 30
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx0 + int(26 * math.cos(a)), cy0 + int(26 * math.sin(a))
        d.polygon([(sx, sy - 5), (sx + 2, sy + 1), (sx + 5, sy + 1), (sx + 2, sy + 3),
                   (sx + 3, sy + 6), (sx, sy + 4), (sx - 3, sy + 6), (sx - 2, sy + 3),
                   (sx - 5, sy + 1), (sx - 2, sy + 1)], fill=GOLD)
    f = font("sans_b", 20)
    cx(d, "\u20ac45BN NO DEAL", f, y1 - 30, GOLD, x0, x1)


def scene_nz(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(58, 110, 70))
    d.rectangle([x0, y1 - 16, x1, y1], fill=(30, 70, 45))
    d.polygon([(x0 + 30, y1 - 16), (x0 + 60, y0 + 22), (x0 + 90, y1 - 16)], fill=(240, 235, 210))
    d.rectangle([x0 + 120, y0 + 30, x1 - 30, y1 - 16], fill=(240, 235, 210))
    for wx in range(x0 + 128, x1 - 36, 16):
        d.rectangle([wx, y0 + 38, wx + 8, y0 + 48], fill=NAVY)
    f = font("sans_b", 22)
    cx(d, "65-65", f, y0 + 6, WHITE, x0, x1)


def scene_sea(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(120, 165, 175))
    d.ellipse([x1 - 46, y0 + 6, x1 - 18, y0 + 34], fill=(250, 210, 120))
    d.rectangle([x0, y0 + 34, x1, y1], fill=(40, 90, 110))
    for wy in range(y0 + 40, y1 - 4, 8):
        d.line([x0 + 6, wy, x1 - 6, wy], fill=(90, 140, 155), width=1)
    d.polygon([(x0 + 30, y0 + 30), (x1 - 30, y0 + 30), (x1 - 44, y1 - 12),
               (x0 + 44, y1 - 12)], fill=(25, 25, 30))
    d.rectangle([x0 + 60, y0 + 14, x0 + 110, y0 + 30], fill=(200, 60, 40))
    d.rectangle([x0 + 120, y0 + 18, x0 + 160, y0 + 30], fill=(220, 180, 60))


def scene_chart(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(240, 235, 210))
    for i, bh in enumerate([10, 16, 14, 24, 20, 32]):
        bx = x0 + 14 + i * 34
        d.rectangle([bx, y1 - 8 - bh, bx + 20, y1 - 8], fill=(46, 107, 52))
    d.line([(x0 + 10, y1 - 14), (x0 + 60, y1 - 30), (x0 + 110, y1 - 24),
            (x0 + 160, y1 - 44), (x1 - 12, y1 - 52)], fill=RED, width=4)
    d.polygon([(x1 - 26, y1 - 52), (x1 - 10, y1 - 52), (x1 - 18, y1 - 62)], fill=RED)
    f = font("sans_b", 18)
    cx(d, "+4.2%", f, y0 + 4, (46, 107, 52), x0, x1)


def scene_storm(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(70, 80, 95))
    for ex, ey, er in [(0.25, 0.30, 26), (0.5, 0.22, 32), (0.75, 0.32, 26)]:
        px, py = x0 + int((x1 - x0) * ex), y0 + int((y1 - y0) * ey)
        d.ellipse([px - er, py - er // 2, px + er, py + er // 2], fill=(200, 200, 205))
    d.polygon([(x0 + 150, y0 + 34), (x0 + 132, y0 + 62), (x0 + 148, y0 + 62),
               (x0 + 136, y0 + 86), (x0 + 162, y0 + 52), (x0 + 146, y0 + 52)],
              fill=(250, 220, 60))
    for rx in range(x0 + 12, x1 - 8, 18):
        d.line([rx, y1 - 22, rx - 5, y1 - 8], fill=(150, 180, 200), width=2)


def scene_chip(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(20, 30, 45))
    d.rectangle([x0 + 70, y0 + 12, x1 - 70, y1 - 12], fill=(40, 90, 70),
                outline=GOLD, width=2)
    d.rectangle([x0 + 95, y0 + 24, x1 - 95, y1 - 24], fill=(20, 60, 50))
    for px in range(x0 + 78, x1 - 78, 16):
        d.line([px, y0 + 4, px, y0 + 12], fill=GOLD, width=2)
        d.line([px, y1 - 12, px, y1 - 4], fill=GOLD, width=2)
    for py in range(y0 + 20, y1 - 20, 16):
        d.line([x0 + 62, py, x0 + 70, py], fill=GOLD, width=2)
        d.line([x1 - 70, py, x1 - 62, py], fill=GOLD, width=2)


def scene_virus(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(240, 230, 210))
    r = random.Random(23)
    for _ in range(16):
        px, py = r.randint(x0 + 12, x1 - 12), r.randint(y0 + 10, y1 - 10)
        rad = r.randint(4, 9)
        d.ellipse([px - rad, py - rad, px + rad, py + rad], fill=(150, 30, 30))
        for ang in range(0, 360, 60):
            import math
            ex = px + int((rad + 4) * math.cos(math.radians(ang)))
            ey = py + int((rad + 4) * math.sin(math.radians(ang)))
            d.line([px, py, ex, ey], fill=(150, 30, 30), width=1)


def scene_flags(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(235, 228, 200))
    cols = [(179, 39, 30), (255, 255, 255), (46, 107, 52)]
    for i, c in enumerate(cols):
        fx = x0 + 18 + i * 66
        d.rectangle([fx, y0 + 12, fx + 52, y1 - 16], fill=c, outline=INK, width=1)
        d.line([fx + 26, y0 + 12, fx + 26, y1 - 6], fill=INK, width=2)
    d.ellipse([x0 + 30, y0 + 20, x0 + 52, y0 + 42], outline=WHITE, width=2)


def scene_flame(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(35, 30, 40))
    for tx in (0.2, 0.45, 0.7):
        px = x0 + int((x1 - x0) * tx)
        d.rectangle([px - 8, y0 + 30, px + 8, y1 - 8], fill=(90, 90, 95))
        d.polygon([(px - 8, y0 + 30), (px, y0 + 18), (px + 8, y0 + 30)], fill=(120, 120, 125))
    d.polygon([(x0 + 100, y1 - 8), (x0 + 118, y0 + 26), (x0 + 128, y0 + 44),
               (x0 + 140, y0 + 24), (x0 + 152, y1 - 8)], fill=(232, 120, 30))
    d.polygon([(x0 + 116, y1 - 8), (x0 + 126, y0 + 40), (x0 + 136, y1 - 8)],
              fill=(250, 200, 90))


def scene_city(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(60, 50, 70))
    r = random.Random(31)
    x = x0 + 8
    while x < x1 - 20:
        bw, bh = r.randint(22, 34), r.randint(22, 44)
        d.rectangle([x, y1 - 8 - bh, x + bw, y1 - 8], fill=(25, 25, 35))
        for wy in range(y1 - 8 - bh + 5, y1 - 12, 10):
            for wx in range(x + 4, x + bw - 4, 9):
                if r.random() < 0.5:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(250, 200, 90))
        x += bw + 6
    d.ellipse([x1 - 34, y0 + 6, x1 - 14, y0 + 26], fill=(240, 220, 180))


def scene_radar(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(10, 45, 25))
    cx0, cy0 = (x0 + x1) // 2, (y0 + y1) // 2
    for rad in (14, 26, 38):
        d.ellipse([cx0 - rad, cy0 - rad, cx0 + rad, cy0 + rad],
                  outline=(60, 180, 90), width=1)
    d.line([cx0, cy0, cx0 + 30, cy0 - 24], fill=(120, 230, 140), width=2)
    d.ellipse([cx0 + 24, cy0 - 30, cx0 + 30, cy0 - 24], fill=(250, 220, 60))
    d.ellipse([cx0 - 20, cy0 + 8, cx0 - 14, cy0 + 14], fill=RED)


def scene_factory(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(150, 150, 145))
    d.rectangle([x0 + 20, y0 + 34, x1 - 20, y1 - 8], fill=(70, 70, 78))
    for sx in (0.3, 0.5, 0.68):
        px = x0 + int((x1 - x0) * sx)
        d.rectangle([px - 5, y0 + 14, px + 5, y0 + 34], fill=(90, 90, 95))
        d.ellipse([px - 8, y0 + 4, px + 8, y0 + 16], fill=(220, 220, 220))
    d.polygon([(x0 + 40, y0 + 20), (x0 + 52, y0 + 20), (x0 + 46, y0 + 30)],
              fill=(30, 30, 35))
    d.ellipse([x0 + 44, y0 + 28, x0 + 48, y0 + 32], fill=RED)


def scene_blackout(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(12, 12, 20))
    r = random.Random(47)
    x = x0 + 10
    while x < x1 - 24:
        bw, bh = r.randint(24, 36), r.randint(24, 46)
        d.rectangle([x, y1 - 6 - bh, x + bw, y1 - 6], fill=(30, 30, 42))
        if r.random() < 0.6:
            wx, wy = x + r.randint(4, bw - 8), y1 - 6 - bh + r.randint(5, 12)
            d.rectangle([wx, wy, wx + 5, wy + 6], fill=(250, 200, 90))
        x += bw + 8
    d.ellipse([x1 - 36, y0 + 6, x1 - 16, y0 + 26], fill=(235, 235, 220))


def scene_boat(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(140, 180, 190))
    d.rectangle([x0, y0 + 30, x1, y1], fill=(45, 95, 115))
    for wy in range(y0 + 36, y1 - 4, 9):
        d.line([x0 + 6, wy, x1 - 6, wy], fill=(90, 145, 160), width=1)
    d.polygon([(x0 + 60, y0 + 28), (x1 - 60, y0 + 28), (x1 - 80, y1 - 12),
               (x0 + 80, y1 - 12)], fill=(120, 60, 30))
    for px in range(x0 + 90, x1 - 90, 16):
        d.ellipse([px, y0 + 16, px + 6, y0 + 22], fill=(30, 30, 35))


SCENES = {"drones": scene_drones, "mic": scene_mic, "eu": scene_eu, "nz": scene_nz,
          "sea": scene_sea, "chart": scene_chart, "storm": scene_storm,
          "chip": scene_chip, "virus": scene_virus, "flags": scene_flags,
          "flame": scene_flame, "city": scene_city, "radar": scene_radar,
          "factory": scene_factory, "blackout": scene_blackout, "boat": scene_boat}

# ---- PETA: poligon benua kasar (lon, lat), proyeksi equirectangular ----
CONTINENTS = {
    "NA": [(-168, 66), (-155, 71), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
           (-85, 66), (-80, 73), (-70, 62), (-65, 60), (-60, 52), (-55, 47),
           (-60, 47), (-65, 44), (-70, 42), (-74, 40), (-76, 35), (-80, 32),
           (-81, 25), (-84, 30), (-89, 30), (-93, 30), (-97, 26), (-97, 19),
           (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-80, 9), (-77, 8),
           (-79, 9), (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19),
           (-96, 19), (-105, 20), (-110, 24), (-114, 29), (-120, 34),
           (-124, 42), (-125, 49), (-130, 54), (-135, 58), (-145, 60),
           (-155, 58), (-165, 60), (-168, 66)],
    "SA": [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
           (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
           (-70, -54), (-66, -55), (-68, -50), (-65, -45), (-62, -40),
           (-58, -34), (-52, -32), (-48, -28), (-41, -22), (-38, -15),
           (-35, -8), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
           (-58, 6), (-62, 9), (-68, 10), (-72, 11), (-77, 8), (-80, 9)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (8, 57), (10, 59),
           (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (30, 70),
           (40, 68), (44, 68), (40, 60), (35, 55), (30, 50), (28, 45),
           (23, 40), (19, 42), (12, 44), (8, 44), (3, 43), (-2, 37), (-10, 36)],
    "AF": [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
           (51, 11), (48, 0), (40, -10), (36, -18), (32, -26), (26, -34),
           (19, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5),
           (-16, 12), (-17, 15), (-16, 20), (-10, 31), (-6, 35)],
    "AS": [(30, 62), (40, 68), (60, 69), (70, 72), (80, 73), (100, 77),
           (110, 74), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60),
           (162, 56), (158, 52), (142, 50), (140, 40), (135, 35), (130, 33),
           (127, 35), (122, 38), (120, 32), (110, 20), (108, 12), (105, 9),
           (100, 8), (98, 12), (92, 16), (88, 22), (80, 15), (77, 8),
           (72, 20), (66, 25), (60, 25), (57, 26), (52, 26), (48, 29),
           (44, 29), (40, 30), (36, 36), (35, 36), (30, 36), (30, 42),
           (28, 45), (30, 50), (30, 62)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
           (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
           (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
           (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
           (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
}


# ---- LAYOUT ----
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    audit = []

    # region counts dihitung dari data (kicker + bar HARUS sama)
    all_stories = HEROES + CARDS + [
        dict(n=n, region=r, badge=b) for (n, r, b, _t) in ALSO]
    n_stories = len(all_stories)
    counts = {}
    for s in all_stories:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    n_regions = len(counts)
    assert n_stories == 36, n_stories
    assert sum(counts.values()) == 36
    for s in HEROES + CARDS:
        assert s["badge"] in ("C", "R", "CL", "O"), s
        assert s["source"], s
    for (n, r, b, t) in ALSO:
        assert b in ("C", "R", "CL", "O"), (n, b)
        assert len(t) <= 50, (n, t)

    # (1) kicker
    f_kick = font("sans_b", 14)
    cx(d, "THE WORLD IN ONE DAY", f_kick, 10, NAVY, M, W - M)
    d.line([M, 30, W - M, 30], fill=INK, width=1)

    # (2) judul tanggal raksasa, satu baris, "27 November 2026" merah
    size = 76
    while size > 56:
        f_t = font("serif_b", size)
        w1 = d.textlength("Friday ", font=f_t)
        w2 = d.textlength("27 November 2026", font=f_t)
        if w1 + w2 <= CW:
            break
        size -= 2
    audit.append(f"title_font={size}")
    assert size >= 60, size  # judul = teks terbesar di halaman
    x = M + (CW - (w1 + w2)) / 2
    d.text((x, 36), "Friday ", font=f_t, fill=INK)
    d.text((x + w1, 36), "27 November 2026", font=f_t, fill=RED)

    # (3) kicker jumlah cerita/region (HARUS sama dengan hitungan data)
    f_k2 = font("sans_b", 15)
    cx(d, f"{n_stories} STORIES \u00b7 {n_regions} REGIONS", f_k2, 116, NAVY, M, W - M)

    # (4) strip 6 angka besar + label
    y = 140
    cell = CW // 6
    f_num = font("sans_b", 22)
    f_lab = font("sans", 10)
    for i, (num, lab) in enumerate(STRIP6):
        x0 = M + i * cell
        cx(d, num, f_num, y, RED if i == 2 else NAVY, x0, x0 + cell)
        cx(d, lab, f_lab, y + 26, GREY, x0, x0 + cell)
        if i:
            d.line([x0, y + 2, x0, y + 38], fill=(200, 190, 160), width=1)
    d.line([M, y + 44, W - M, y + 44], fill=INK, width=1)

    # (5) bar warna region + hitungan
    y = 192
    f_reg = font("sans_b", 11)
    order = sorted(counts, key=lambda r: -counts[r])
    chips = [(r, counts[r], d.textlength(f"{r} {counts[r]}", font=f_reg) + 18)
             for r in order]
    total = sum(w for _r, _c, w in chips) + 10 * (len(chips) - 1)
    assert total <= CW, total
    x = M + (CW - total) / 2
    for r, c, w in chips:
        d.rounded_rectangle([x, y, x + w, y + 22], radius=4, fill=REGION_COLORS[r])
        d.text((x + 9, y + 5), f"{r} {c}", font=f_reg, fill=WHITE)
        x += w + 10

    # (6) strip UTC — HANYA timestamp terverifikasi
    f_utc = font("sans_b", 11)
    f_utc2 = font("sans", 11)
    t1 = "THE DAY IN UTC  —  "
    wu = d.textlength(t1, font=f_utc) + d.textlength(UTC_STRIP, font=f_utc2)
    x = M + (CW - wu) / 2
    d.text((x, 222), t1, font=f_utc, fill=NAVY)
    d.text((x + d.textlength(t1, font=f_utc), 222), UTC_STRIP, font=f_utc2, fill=INK)

    # (7) hero 3 kolom sejajar, art di atas
    hero_y, hero_h, hero_art = 244, 216, 92
    assert hero_art >= 85
    hw = (CW - 2 * 12) // 3
    f_hh = font("serif_b", 16)
    f_hd = font("sans", 11)
    f_hw = font("serif", 11)
    f_hs = font("sans", 10)
    for i, hs in enumerate(HEROES):
        x0 = M + i * (hw + 12)
        x1 = x0 + hw
        SCENES[hs["scene"]](d, x0, hero_y, x1, hero_y + hero_art)
        d.rectangle([x0, hero_y, x1, hero_y + hero_art], outline=INK, width=1)
        nb = font("sans_b", 13)
        d.ellipse([x0 + 6, hero_y + 6, x0 + 30, hero_y + 30], fill=NAVY)
        d.text((x0 + 12, hero_y + 10), str(hs["n"]), font=nb, fill=WHITE)
        d.ellipse([x1 - 30, hero_y + 6, x1 - 6, hero_y + 30], fill=RED)
        bl = font("sans_b", 12)
        tw = d.textlength(hs["badge"], font=bl)
        d.text((x1 - 18 - tw / 2, hero_y + 10), hs["badge"], font=bl, fill=WHITE)
        yy = hero_y + hero_art + 6
        for ln in wrap(d, hs["head"], f_hh, hw):
            d.text((x0, yy), ln, font=f_hh, fill=INK)
            yy += 18
        yy += 2
        for ln in wrap(d, hs["deck"], f_hd, hw):
            d.text((x0, yy), ln, font=f_hd, fill=(50, 50, 50))
            yy += 13
        yy += 2
        for ln in wrap(d, hs["why"], f_hw, hw):
            d.text((x0, yy), ln, font=f_hw, fill=NAVY)
            yy += 13
        yy += 2
        d.text((x0, yy), "Source: " + hs["source"], font=f_hs, fill=GREY)
        yy += 12
        assert yy <= hero_y + hero_h, (hs["n"], yy, hero_y + hero_h)
        audit.append(f"hero{hs['n']}_art={hero_art}px")

    # (8) band angka navy DI BAWAH hero
    y = 466
    d.rectangle([M, y, W - M, y + 36], fill=NAVY)
    f_nn = font("sans_b", 16)
    f_nl = font("sans", 9)
    for i, (num, lab) in enumerate(NAVY6):
        x0 = M + i * cell
        cx(d, num, f_nn, y + 3, GOLD, x0, x0 + cell)
        cx(d, lab, f_nl, y + 21, WHITE, x0, x0 + cell)

    # (9) grid kartu 4x3
    card_y, card_h, card_art = 508, 112, 51
    assert card_art >= 45 and card_art / card_h >= 0.45
    audit.append(f"card_art={card_art}px {card_art / card_h * 100:.1f}%")
    cw4 = (CW - 3 * 8) // 4
    f_ch = font("sans_b", 10)
    f_cd = font("sans", 10)
    f_cs = font("sans", 9)
    f_cb = font("sans_b", 11)
    for i, cd in enumerate(CARDS):
        r, c = divmod(i, 4)
        x0 = M + c * (cw4 + 8)
        y0 = card_y + r * (card_h + 6)
        x1, y1 = x0 + cw4, y0 + card_h
        SCENES[cd["scene"]](d, x0, y0, x1, y0 + card_art)
        d.rectangle([x0, y0, x1, y0 + card_art], outline=INK, width=1)
        d.rectangle([x0, y0, x1, y1], outline=(190, 180, 150), width=1)
        d.ellipse([x0 + 5, y0 + 5, x0 + 25, y0 + 25], fill=NAVY)
        d.text((x0 + 9, y0 + 8), str(cd["n"]), font=f_cb, fill=WHITE)
        bw = d.textlength(cd["badge"], font=f_cb)
        d.ellipse([x1 - 25, y0 + 5, x1 - 5, y0 + 25], fill=RED)
        d.text((x1 - 15 - bw / 2, y0 + 8), cd["badge"], font=f_cb, fill=WHITE)
        f_rg = font("sans_b", 8)
        rgw = d.textlength(cd["region"], font=f_rg)
        d.rectangle([x0 + 3, y0 + card_art - 14, x0 + 9 + rgw, y0 + card_art - 2],
                    fill=NAVY)
        d.text((x0 + 6, y0 + card_art - 13), cd["region"], font=f_rg, fill=WHITE)
        yy = y0 + card_art + 3
        hl = wrap(d, cd["head"], f_ch, cw4 - 2)
        assert len(hl) <= 2, (cd["n"], hl)
        for ln in hl:
            d.text((x0 + 2, yy), ln, font=f_ch, fill=INK)
            yy += 12
        dl = wrap(d, cd["deck"], f_cd, cw4 - 2)
        assert len(dl) <= 2, (cd["n"], dl)
        for ln in dl:
            d.text((x0 + 2, yy), ln, font=f_cd, fill=(50, 50, 50))
            yy += 12
        d.text((x0 + 2, yy), "Source: " + cd["source"], font=f_cs, fill=GREY)
        yy += 10
        assert yy <= y1 + 1, (cd["n"], yy, y1)
    cards_end = card_y + 3 * card_h + 2 * 6
    assert cards_end == 856, cards_end

    # (10) ALSO kiri + peta kanan-bawah
    y0 = 862
    f_ah = font("sans_b", 12)
    d.text((M, y0), "ALSO ON FRIDAY  —  21 MORE DATED BRIEFS", font=f_ah, fill=NAVY)
    d.line([M, y0 + 16, M + 560, y0 + 16], fill=INK, width=1)
    f_ai = font("sans", 10)
    f_an = font("sans_b", 10)
    col_w = 274
    for j, (n, _r, _b, t) in enumerate(ALSO):
        col, row = divmod(j, 11)
        xx = M + col * (col_w + 12)
        yy = y0 + 20 + row * 11
        line = f"{n}. {t}"
        assert d.textlength(line, font=f_ai) <= col_w, (n, line)
        d.text((xx, yy), f"{n}.", font=f_an, fill=RED)
        d.text((xx + 20, yy), t, font=f_ai, fill=INK)
    also_end = y0 + 20 + 11 * 11

    # peta dotted/tan: poligon benua dikenali, pin bernomor = nomor cerita
    mx0, my0, mx1, my1 = 600, 862, 1000, 966
    map_w = mx1 - mx0
    assert map_w >= 240, map_w
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=INK, width=1)
    f_mt = font("sans_b", 10)
    d.text((mx0 + 8, my0 + 4), "WHERE IT HAPPENED", font=f_mt, fill=NAVY)
    top, bot = my0 + 18, my1 - 4
    lat_hi, lat_lo = 72.0, -48.0

    def proj(lon, lat):
        px = mx0 + (lon + 180.0) / 360.0 * map_w
        py = top + (lat_hi - lat) / (lat_hi - lat_lo) * (bot - top)
        return px, py

    for pts in CONTINENTS.values():
        d.polygon([proj(lo, la) for lo, la in pts], fill=TAN, outline=(150, 120, 70))
    pins = [(s["n"], s["pin"]) for s in HEROES + CARDS] + [(16, (-15.6, 28.3))]
    nudge = {1: (0, 0), 2: (-10, -5), 3: (8, -4), 4: (0, 0), 5: (0, 0), 6: (0, 0),
             7: (0, 0), 8: (0, 0), 9: (0, 0), 10: (-10, 8), 11: (0, 0), 12: (10, 4),
             13: (6, -9), 14: (10, -9), 15: (10, 8), 16: (0, 0)}
    # kota pin: Kyiv, London, Brussels, Wellington, Hormuz, Shanghai, New York,
    # Beijing, Kinshasa, Ankara, Jazan, Gaza, Riga, Tula, Sevastopol, Canary.
    f_pn = font("sans_b", 8)
    for n, (lon, lat) in pins:
        assert -180 <= lon <= 180 and -90 <= lat <= 90, (n, lon, lat)
        px, py = proj(lon, lat)
        dx, dy = nudge[n]
        px, py = px + dx, py + dy
        assert mx0 <= px <= mx1 and top <= py <= my1, (n, px, py)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
        tw = d.textlength(str(n), font=f_pn)
        d.text((px - tw / 2, py - 5), str(n), font=f_pn, fill=WHITE)

    # (11) DATE CHECK = kotak border merah (Set 1)
    dx0, dy0, dx1, dy1 = 600, 970, 1000, 1018
    d.rectangle([dx0, dy0, dx1, dy1], outline=RED, width=2)
    f_dc = font("sans_b", 10)
    d.text((dx0 + 6, dy0 + 2), "DATE CHECK — LEFT OUT ON PURPOSE", font=f_dc, fill=RED)
    f_dt = font("sans", 9)
    yy = dy0 + 14
    for ln in wrap(d, "Excluded: " + DATE_EXCLUDED, f_dt, dx1 - dx0 - 12):
        d.text((dx0 + 6, yy), ln, font=f_dt, fill=INK)
        yy += 11
    for ln in wrap(d, "Not yet: " + DATE_NOTYET, f_dt, dx1 - dx0 - 12):
        d.text((dx0 + 6, yy), ln, font=f_dt, fill=INK)
        yy += 11
    assert yy <= dy1 + 1, yy

    # (12) HOW SURE + footer sumber
    f_hs2 = font("sans", 9)
    d.text((M, 1005), "HOW SURE:  O = official  \u00b7  C = confirmed (2+ outlets)  "
           "\u00b7  R = reported (1 outlet)  \u00b7  CL = claim (one side)",
           font=f_hs2, fill=GREY)
    f_ft = font("sans", 9)
    cx(d, "Sources: Kyiv Post \u00b7 BBC \u00b7 AP \u00b7 RNZ \u00b7 Reuters \u00b7 "
       "Brief Daily \u00b7 OpenChronicle \u00b7 Wire reports. Scenes are drawn "
       "illustrations, not photographs.", f_ft, 1014, GREY, M, W - M)
    return img, audit, counts


def main():
    img, audit, counts = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    raw = open(out, "rb").read()
    assert img.size == (1024, 1024), img.size
    assert len(raw) <= 1024 * 1024, len(raw)
    print("stories=36 regions=%d counts=%s" % (len(counts), counts))
    print("size=%dx%d bytes=%d sha256=%s" % (img.size[0], img.size[1], len(raw),
          hashlib.sha256(raw).hexdigest()))
    for a in audit:
        print("audit: " + a)
    print("checks: title-largest OK, strip6 OK, navy-band-below-hero OK, "
          "card-art>=45pct OK, hero-art>=85px OK, map>=240px OK, "
          "pins OK, date-check-red-box OK, how-sure OK, sources-per-card OK")


if __name__ == "__main__":
    main()
