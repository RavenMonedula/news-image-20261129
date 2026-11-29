#!/usr/bin/env python3
"""Draw 'The World in One Day - 29 November 2026' v3 (1024x1024 PNG).

Layout from the user's 3 reference concepts: tiny 'THE WORLD IN ONE DAY'
top line with a red rule under it, giant serif 'Sunday 29 November 2026', red serif lede, stat band
with big red numbers + captions, region chips, navy UTC bar, 3 heroes with
kicker + city line + WHY IT MATTERS, 10 mediums with scene-top gold tag +
city line, ALSO list with sources, real lon/lat world map, red DATE CHECK
box with a correction. Every story verified as 29 Nov.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (28, 28, 28)
MUTED = (110, 105, 95)
CARD = (255, 255, 255)
RED = (178, 34, 34)
NAVY = (31, 78, 121)
GREEN = (46, 125, 50)
AMBER = (176, 124, 0)
GOLD = (184, 138, 0)
GOLD_BG = (246, 230, 180)
LINE = (200, 192, 178)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


F_TOP = font("DejaVuSans-Bold.ttf", 11)
F_DATE_BIG = font("DejaVuSerif-Bold.ttf", 54)
F_DATE = font("DejaVuSerif-Bold.ttf", 26)
F_SECT = font("DejaVuSerif-Bold.ttf", 18)
F_LEDE = font("DejaVuSerif-Bold.ttf", 17)
F_STAT_N = font("DejaVuSerif-Bold.ttf", 22)
F_STAT_C = font("DejaVuSans.ttf", 10)
F_CHIP = font("DejaVuSans-Bold.ttf", 13)
F_UTC = font("DejaVuSans.ttf", 13)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_CITY = font("DejaVuSans-Bold.ttf", 11)
F_CITY_M = font("DejaVuSans-Bold.ttf", 10)
F_HERO_H = font("DejaVuSerif-Bold.ttf", 21)
F_HERO_B = font("DejaVuSerif.ttf", 13)
F_WHY_L = font("DejaVuSans-Bold.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 12)
F_MED_H = font("DejaVuSerif-Bold.ttf", 15)
F_MED_B = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_TAG_SC = font("DejaVuSans-Bold.ttf", 10)
F_MARK = font("DejaVuSans-Bold.ttf", 10)
F_ALSO = font("DejaVuSans.ttf", 12)
F_KEY = font("DejaVuSans.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 11)
F_SMALL = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 11)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 11)
F_FOOT_S = font("DejaVuSans.ttf", 10)

MARKS = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED}

TRUNC = []


def wrap(d, text, f, width):
    """Greedy wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, f, width, max_lines):
    """Wrap to max_lines; record truncation if text does not fit."""
    lines = wrap(d, text, f, width)
    if len(lines) > max_lines:
        TRUNC.append((text, len(lines), max_lines))
        lines = lines[:max_lines]
    return lines


def draw_mark(d, x, y, mark):
    c = MARKS[mark]
    w = d.textlength(mark, font=F_MARK) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=c)
    d.text((x + 5, y + 2), mark, font=F_MARK, fill=(255, 255, 255))
    return w


def draw_badge(d, cx, cy, num):
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
              outline=(255, 255, 255), width=1)
    t = str(num)
    tw = d.textlength(t, font=F_NUM)
    d.text((cx - tw / 2, cy - 7), t, font=F_NUM, fill=(255, 255, 255))


def draw_tag(d, x, y, tag):
    w = d.textlength(tag, font=F_TAG) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=GOLD_BG,
                        outline=GOLD, width=1)
    d.text((x + 5, y + 2), tag, font=F_TAG, fill=(120, 85, 0))
    return w


# ---- stories: (num, mark, headline, body, why, source, gold tag, scene,
#                kicker, place, lon, lat)
HEROES = [
    (1, "CONFIRMED", "Spain votes today",
     "38.7m voters choose 350 Congress seats; 176 make a majority. Polls close 20:00 CET.",
     "A PP-Vox win puts the far right in government for the first time since Franco.",
     "REUTERS", "38.7M VOTE", "ballot",
     "350 SEATS · POLLS TO 20:00", "MADRID · ELECTION", -3.7, 40.4),
    (2, "CONFIRMED", "Taiwan: referendum passes",
     "Nuclear referendum passes 62%; KMT takes 11 of 22 posts to the DPP's 10.",
     "Ends the 'nuclear-free homeland' policy; the DPP's best local night in a decade.",
     "ANI", "62% YES", "referendum",
     "KMT 11 · DPP 10", "TAIPEI · REFERENDUM", 121.6, 25.0),
    (3, "REPORTED", "Two more tankers hit in Hormuz",
     "Two more tankers hit mines near Khasab, IRGC Navy says; the strait stays closed.",
     "The Gulf's oil route is shut by war; every hull is a rumour until it is named.",
     "IRGC / ANI", "2 MORE HIT", "tankers",
     "TWO TANKERS — CLAIM", "STRAIT OF HORMUZ · WAR", 56.2, 26.2),
]

MEDIUMS = [
    (4, "REPORTED", "Kyiv: 140 drones overnight",
     "Ukraine's air force counts 140 drones in the night barrage, 101 downed.",
     "UKR AF", "101 DOWNED", "drones", "KYIV · WAR", 30.5, 50.5),
    (5, "REPORTED", "Saudi stops 3 Houthi missiles",
     "Sunday wave: one ballistic missile to Riyadh, two to the Eastern Province.",
     "SPA", "3 STOPPED", "missiles", "RIYADH · WAR", 46.7, 24.6),
    (6, "CONFIRMED", "Swiss vote on pensions, taxes",
     "Four questions in one day: VAT rise for pensions, fireworks curbs, couples' tax.",
     "SWI", "4 VOTES", "ballot", "BERN · VOTE", 5.5, 48.0),
    (7, "CONFIRMED", "OPEC+ meets on 2027 quotas",
     "21 members meet online today; Q1 targets expected to hold. Brent $95.44.",
     "REUTERS", "BRENT $95.44", "opec", "VIENNA · OPEC", 16.4, 48.2),
    (8, "REPORTED", "Israel unity talks open",
     "Eisenkot invites Netanyahu to negotiate now; rotation deal on the table.",
     "REUTERS", "UNITY TALKS", "unity", "JERUSALEM · PM", 37.5, 33.0),
    (9, "REPORTED", "US downs Iran-linked drones",
     "US intercepts drones believed to have Iran ties at a UK air station.",
     "FT", "DRONES DOWNED", "drones", "LAKENHEATH", 0.5, 52.4),
    (10, "CLAIM", "Hamas: al-Hayya survived",
     "Hamas says Israel tried to kill Izz al-Din al-Hayya in Gaza City; he lived.",
     "HAMAS", "SURVIVED", "gaza", "GAZA CITY · WAR", 33.0, 30.0),
    (11, "REPORTED", "Myanmar strikes kill 60",
     "Three days of airstrikes, 21 dead at a wedding in Moe Bye, five of them children.",
     "AFP", "60 DEAD", "myanmar", "MOE BYE · WAR", 97.0, 19.7),
    (12, "CONFIRMED", "Davis Cup final today",
     "Spain face Italy in Bologna, 15:00 CET; Spain beat Britain 2-0 in the semis.",
     "ATP", "FINAL", "tennis", "BOLOGNA · CUP", 13.5, 43.0),
    (13, "CONFIRMED", "Qatar GP today",
     "Race 16:00 UTC in Lusail; Russell on pole, 1:21.695.",
     "F1", "POLE 1:21.695", "race", "LUSAIL · RACING", 51.5, 25.4),
]

ALSO = [
    "Kunar toll rises to 10 dead, 110 hurt — AP",
    "Deir ez-Zor: 2 security killed — Reuters",
    "Lebanon fears Israeli sea zone — Reuters",
    "Iran claims drone downed over Hormuz — IRNA",
    "WWE's Bronson Reed dies, 38 — AP",
    "WHO: measles gaps in SE Asia — WHO",
    "UN: hunger worsens in 16 hotspots — UN",
    "Canada backs Syria rebuild — Reuters",
    "USAID site stresses 'weaponization' — USAID",
    "Akasa Air extends Jeddah halt — Reuters",
    "Princess Kate mountain film — BBC",
    "Arsenal host Man City, 16:30 — BBC",
    "Spain: 163,000 ballots suspended — Reuters",
    "Iran FM: Navy guards the Gulf — IRNA",
    "US denies Cloud One breach fears — Pentagon",
    "Greek president in Istanbul — ANA",
    "Zelensky meets Europe court chief — Reuters",
    "Tokyo talks push MDB lending — Reuters",
    "Spain: 1m+ postal votes to count — El País",
    "UK pensions still offline after attack — UK govt",
    "Cygnus launches to ISS, 15:47 UTC — NASA",
    "US: busiest travel day ever, 3M+ flyers — TSA",
]

REGIONS = [("EUROPE", 13, NAVY), ("MIDDLE EAST", 9, RED),
           ("NORTH AMERICA", 6, (0, 112, 192)), ("ASIA", 6, (0, 128, 128)),
           ("WORLD", 1, (120, 120, 120))]

STATS = [("38.7M", "voters in Spain today"),
         ("62%", "yes, Taiwan referendum"),
         ("140", "drones over Kyiv"),
         ("101", "downed by Ukraine"),
         ("3", "missiles stopped"),
         ("$95.44", "Brent crude")]

UTC_STRIP = ("SUNDAY IN UTC  ·  00:30 Taipei  ·  08:00 Spain polls open  ·  "
             "12:00 Swiss close  ·  14:00 Davis Cup  ·  "
             "16:00 Qatar GP  ·  19:00 Spain polls close")

DATE_CHECK_1 = ("Every story happened, or was first reported, on Sunday 29 Nov "
                "2026. Left out (all Sat): LA quake, Kunar blast, Macy's, "
                "Tirana, Aden, Kamchatka.")
DATE_CHECK_2 = ("UK migration, Krasnodar (26 Nov) · US growth 4.3% (25 Nov) "
                "· Fernandes (27 Nov). CORRECTION: Kyiv's barrage was 140 "
                "drones, 101 downed — 1,246 is Russia's CLAIM.")


# ---- flat-illustration scenes (drawn at the card's scene box) ----
def draw_scene(d, b, kind):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    sky = {"ballot": (186, 214, 235), "tankers": (210, 196, 160),
           "referendum": (186, 214, 235), "opec": (196, 196, 170),
           "unity": (200, 214, 226), "drones": (180, 190, 210),
           "gaza": (214, 196, 170), "myanmar": (214, 190, 160),
           "ukraine": (190, 200, 220), "growth": (190, 216, 190),
           "cyber": (170, 180, 200), "aden": (180, 206, 226),
           "football": (150, 200, 150), "missiles": (30, 40, 70),
           "tennis": (120, 180, 110), "race": (180, 180, 180)}[kind]
    d.rectangle(b, fill=sky)
    if kind == "ballot":
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(120, 160, 110))
        d.rectangle([x0 + w * 0.14, y0 + h * 0.18, x0 + w * 0.44, y0 + h * 0.78],
                    fill=(250, 246, 238), outline=INK, width=2)
        d.rectangle([x0 + w * 0.56, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.70],
                    fill=(178, 34, 34))
        d.rectangle([x0 + w * 0.56, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.30],
                    fill=(255, 200, 0))
        d.line([x0 + w * 0.20, y0 + h * 0.30, x0 + w * 0.25, y0 + h * 0.38,
                x0 + w * 0.38, y0 + h * 0.22], fill=GREEN, width=4)
        for i in range(3):
            d.line([x0 + w * 0.20, y0 + h * (0.46 + i * 0.09),
                    x0 + w * 0.38, y0 + h * (0.46 + i * 0.09)],
                   fill=MUTED, width=2)
        d.ellipse([x0 + w * 0.62, y0 + h * 0.40, x0 + w * 0.80, y0 + h * 0.62],
                  fill=(255, 255, 255), outline=INK, width=2)
        d.text((x0 + w * 0.68, y0 + h * 0.44), "✓", font=F_HERO_H, fill=GREEN)
    elif kind == "tankers":
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(60, 110, 140))
        d.polygon([(x0 + w * 0.08, y0 + h * 0.55), (x0 + w * 0.30, y0 + h * 0.55),
                   (x0 + w * 0.26, y0 + h * 0.42), (x0 + w * 0.12, y0 + h * 0.42)],
                  fill=(90, 60, 50))
        d.rectangle([x0 + w * 0.34, y0 + h * 0.48, x0 + w * 0.72, y0 + h * 0.62],
                    fill=(140, 40, 40))
        d.rectangle([x0 + w * 0.40, y0 + h * 0.36, x0 + w * 0.48, y0 + h * 0.48],
                    fill=(250, 246, 238), outline=INK, width=1)
        d.ellipse([x0 + w * 0.74, y0 + h * 0.18, x0 + w * 0.86, y0 + h * 0.34],
                  fill=(255, 140, 0))
        d.ellipse([x0 + w * 0.70, y0 + h * 0.26, x0 + w * 0.78, y0 + h * 0.38],
                  fill=(255, 200, 0))
        for i in range(3):
            d.ellipse([x0 + w * (0.76 + i * 0.05), y0 + h * 0.10,
                       x0 + w * (0.82 + i * 0.05), y0 + h * 0.20],
                      fill=(120, 120, 120))
        d.line([x0 + w * 0.10, y0 + h * 0.72, x0 + w * 0.90, y0 + h * 0.72],
               fill=(255, 255, 255), width=2)
        d.line([x0 + w * 0.20, y0 + h * 0.84, x0 + w * 0.80, y0 + h * 0.84],
               fill=(255, 255, 255), width=2)
    elif kind == "referendum":
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(120, 160, 110))
        d.ellipse([x0 + w * 0.34, y0 + h * 0.06, x0 + w * 0.66, y0 + h * 0.52],
                  fill=(255, 220, 0), outline=(200, 150, 0), width=3)
        d.line([x0 + w * 0.42, y0 + h * 0.30, x0 + w * 0.47, y0 + h * 0.38,
                x0 + w * 0.60, y0 + h * 0.18], fill=GREEN, width=5)
        d.rectangle([x0 + w * 0.08, y0 + h * 0.66, x0 + w * 0.38, y0 + h * 0.92],
                    fill=(250, 246, 238), outline=INK, width=2)
        d.rectangle([x0 + w * 0.62, y0 + h * 0.66, x0 + w * 0.92, y0 + h * 0.92],
                    fill=(250, 246, 238), outline=INK, width=2)
        d.text((x0 + w * 0.17, y0 + h * 0.70), "YES", font=F_TAG, fill=GREEN)
        d.text((x0 + w * 0.72, y0 + h * 0.70), "NO", font=F_TAG, fill=RED)
    elif kind == "opec":
        d.rectangle([x0, y0 + h * 0.60, x1, y1], fill=(140, 120, 90))
        d.polygon([(x0 + w * 0.10, y0 + h * 0.60), (x0 + w * 0.16, y0 + h * 0.20),
                   (x0 + w * 0.22, y0 + h * 0.60)], fill=(60, 60, 60))
        d.polygon([(x0 + w * 0.30, y0 + h * 0.60), (x0 + w * 0.36, y0 + h * 0.28),
                   (x0 + w * 0.42, y0 + h * 0.60)], fill=(60, 60, 60))
        d.ellipse([x0 + w * 0.58, y0 + h * 0.30, x0 + w * 0.88, y0 + h * 0.72],
                  fill=(40, 40, 40))
        d.rectangle([x0 + w * 0.58, y0 + h * 0.44, x0 + w * 0.88, y0 + h * 0.56],
                    fill=(255, 200, 0))
        d.text((x0 + w * 0.63, y0 + h * 0.46), "$95", font=F_TAG, fill=INK)
        d.line([x0 + w * 0.05, y0 + h * 0.80, x0 + w * 0.95, y0 + h * 0.80],
               fill=(255, 255, 255), width=2)
    elif kind == "unity":
        d.rectangle([x0, y0 + h * 0.65, x1, y1], fill=(140, 150, 140))
        d.rectangle([x0 + w * 0.10, y0 + h * 0.30, x0 + w * 0.90, y0 + h * 0.65],
                    fill=(180, 140, 100))
        for i in range(4):
            d.rectangle([x0 + w * (0.14 + i * 0.20), y0 + h * 0.38,
                         x0 + w * (0.28 + i * 0.20), y0 + h * 0.65],
                        fill=(250, 246, 238), outline=INK, width=1)
        d.polygon([(x0 + w * 0.38, y0 + h * 0.08), (x0 + w * 0.50, y0 + h * 0.22),
                   (x0 + w * 0.62, y0 + h * 0.08)], fill=NAVY)
        d.ellipse([x0 + w * 0.42, y0 + h * 0.70, x0 + w * 0.50, y0 + h * 0.82],
                  fill=(255, 210, 180))
        d.ellipse([x0 + w * 0.54, y0 + h * 0.70, x0 + w * 0.62, y0 + h * 0.82],
                  fill=(230, 190, 150))
        d.rectangle([x0 + w * 0.40, y0 + h * 0.82, x0 + w * 0.52, y0 + h * 0.95],
                    fill=NAVY)
        d.rectangle([x0 + w * 0.52, y0 + h * 0.82, x0 + w * 0.64, y0 + h * 0.95],
                    fill=(120, 120, 120))
    elif kind == "drones":
        d.rectangle([x0, y0 + h * 0.70, x1, y1], fill=(110, 130, 110))
        d.ellipse([x0 + w * 0.60, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.42],
                  fill=(255, 255, 255), outline=MUTED, width=1)
        d.ellipse([x0 + w * 0.64, y0 + h * 0.16, x0 + w * 0.82, y0 + h * 0.36],
                  fill=(200, 210, 220))
        d.polygon([(x0 + w * 0.30, y0 + h * 0.30), (x0 + w * 0.46, y0 + h * 0.26),
                   (x0 + w * 0.46, y0 + h * 0.40), (x0 + w * 0.30, y0 + h * 0.38)],
                  fill=(60, 60, 60))
        d.line([x0 + w * 0.46, y0 + h * 0.33, x0 + w * 0.58, y0 + h * 0.30],
               fill=INK, width=3)
        d.line([x0 + w * 0.22, y0 + h * 0.24, x0 + w * 0.54, y0 + h * 0.24],
               fill=(100, 100, 100), width=2)
        d.line([x0 + w * 0.22, y0 + h * 0.42, x0 + w * 0.54, y0 + h * 0.42],
               fill=(100, 100, 100), width=2)
        d.ellipse([x0 + w * 0.14, y0 + h * 0.55, x0 + w * 0.22, y0 + h * 0.65],
                  fill=(255, 140, 0))
        d.polygon([(x0 + w * 0.68, y0 + h * 0.55), (x0 + w * 0.76, y0 + h * 0.48),
                   (x0 + w * 0.84, y0 + h * 0.55), (x0 + w * 0.76, y0 + h * 0.62)],
                  fill=RED)
    elif kind == "gaza":
        d.rectangle([x0, y0 + h * 0.60, x1, y1], fill=(150, 130, 100))
        for i in range(3):
            d.rectangle([x0 + w * (0.08 + i * 0.30), y0 + h * 0.28,
                         x0 + w * (0.30 + i * 0.30), y0 + h * 0.62],
                        fill=(200, 180, 150), outline=INK, width=1)
            d.rectangle([x0 + w * (0.14 + i * 0.30), y0 + h * 0.38,
                         x0 + w * (0.20 + i * 0.30), y0 + h * 0.48],
                        fill=(90, 90, 90))
        d.ellipse([x0 + w * 0.42, y0 + h * 0.06, x0 + w * 0.58, y0 + h * 0.24],
                  fill=(255, 220, 0))
        d.line([x0 + w * 0.10, y0 + h * 0.70, x0 + w * 0.90, y0 + h * 0.70],
               fill=(255, 255, 255), width=2)
        d.polygon([(x0 + w * 0.70, y0 + h * 0.30), (x0 + w * 0.78, y0 + h * 0.22),
                   (x0 + w * 0.86, y0 + h * 0.30)], fill=RED)
    elif kind == "myanmar":
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(110, 150, 100))
        d.polygon([(x0 + w * 0.10, y0 + h * 0.62), (x0 + w * 0.22, y0 + h * 0.30),
                   (x0 + w * 0.34, y0 + h * 0.62)], fill=(180, 140, 90))
        d.polygon([(x0 + w * 0.40, y0 + h * 0.62), (x0 + w * 0.52, y0 + h * 0.38),
                   (x0 + w * 0.64, y0 + h * 0.62)], fill=(160, 120, 80))
        d.rectangle([x0 + w * 0.68, y0 + h * 0.40, x0 + w * 0.90, y0 + h * 0.62],
                    fill=(200, 170, 130), outline=INK, width=1)
        d.polygon([(x0 + w * 0.68, y0 + h * 0.40), (x0 + w * 0.79, y0 + h * 0.28),
                   (x0 + w * 0.90, y0 + h * 0.40)], fill=(150, 50, 50))
        d.ellipse([x0 + w * 0.72, y0 + h * 0.10, x0 + w * 0.84, y0 + h * 0.26],
                  fill=(255, 140, 0))
        d.line([x0 + w * 0.05, y0 + h * 0.75, x0 + w * 0.95, y0 + h * 0.75],
               fill=(255, 255, 255), width=2)
    elif kind == "ukraine":
        d.rectangle([x0, y0 + h * 0.60, x1, y1], fill=(130, 140, 120))
        d.rectangle([x0 + w * 0.08, y0 + h * 0.30, x0 + w * 0.30, y0 + h * 0.62],
                    fill=(200, 180, 140), outline=INK, width=1)
        d.rectangle([x0 + w * 0.36, y0 + h * 0.22, x0 + w * 0.58, y0 + h * 0.62],
                    fill=(180, 160, 120), outline=INK, width=1)
        d.polygon([(x0 + w * 0.62, y0 + h * 0.62), (x0 + w * 0.74, y0 + h * 0.34),
                   (x0 + w * 0.86, y0 + h * 0.62)], fill=(120, 120, 120))
        d.ellipse([x0 + w * 0.76, y0 + h * 0.08, x0 + w * 0.88, y0 + h * 0.24],
                  fill=(255, 200, 0))
        for i in range(3):
            d.line([x0 + w * (0.70 + i * 0.06), y0 + h * 0.30,
                    x0 + w * (0.70 + i * 0.06), y0 + h * 0.44],
                   fill=(255, 140, 0), width=2)
        d.line([x0 + w * 0.10, y0 + h * 0.72, x0 + w * 0.90, y0 + h * 0.72],
               fill=(255, 255, 255), width=2)
    elif kind == "growth":
        d.rectangle([x0, y0 + h * 0.65, x1, y1], fill=(140, 170, 140))
        for i, hh in enumerate((0.20, 0.32, 0.44, 0.56)):
            d.rectangle([x0 + w * (0.12 + i * 0.20), y0 + h * (0.65 - hh),
                         x0 + w * (0.26 + i * 0.20), y0 + h * 0.65],
                        fill=(46, 125, 50))
        d.line([x0 + w * 0.10, y0 + h * 0.50, x0 + w * 0.30, y0 + h * 0.38,
                x0 + w * 0.50, y0 + h * 0.42, x0 + w * 0.72, y0 + h * 0.22,
                x0 + w * 0.90, y0 + h * 0.12], fill=GREEN, width=4)
        d.polygon([(x0 + w * 0.86, y0 + h * 0.08), (x0 + w * 0.94, y0 + h * 0.12),
                   (x0 + w * 0.88, y0 + h * 0.18)], fill=GREEN)
        d.text((x0 + w * 0.60, y0 + h * 0.70), "4.3%", font=F_TAG, fill=INK)
    elif kind == "cyber":
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(90, 100, 120))
        d.rectangle([x0 + w * 0.18, y0 + h * 0.18, x0 + w * 0.82, y0 + h * 0.62],
                    fill=(30, 30, 40), outline=(150, 150, 170), width=2)
        for i in range(3):
            d.line([x0 + w * 0.26, y0 + h * (0.28 + i * 0.10),
                    x0 + w * (0.56 + i * 0.06), y0 + h * (0.28 + i * 0.10)],
                   fill=(80, 220, 120), width=2)
        d.line([x0 + w * 0.62, y0 + h * 0.24, x0 + w * 0.74, y0 + h * 0.36],
               fill=RED, width=3)
        d.line([x0 + w * 0.74, y0 + h * 0.24, x0 + w * 0.62, y0 + h * 0.36],
               fill=RED, width=3)
        d.polygon([(x0 + w * 0.44, y0 + h * 0.68), (x0 + w * 0.50, y0 + h * 0.78),
                   (x0 + w * 0.56, y0 + h * 0.68)], fill=(255, 200, 0))
    elif kind == "aden":
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(50, 100, 130))
        d.rectangle([x0 + w * 0.12, y0 + h * 0.42, x0 + w * 0.60, y0 + h * 0.58],
                    fill=(200, 200, 200), outline=INK, width=1)
        d.rectangle([x0 + w * 0.20, y0 + h * 0.30, x0 + w * 0.30, y0 + h * 0.42],
                    fill=(250, 246, 238), outline=INK, width=1)
        d.polygon([(x0 + w * 0.66, y0 + h * 0.30), (x0 + w * 0.74, y0 + h * 0.42),
                   (x0 + w * 0.82, y0 + h * 0.30)], fill=(255, 255, 255))
        d.line([x0 + w * 0.66, y0 + h * 0.42, x0 + w * 0.82, y0 + h * 0.42],
               fill=INK, width=2)
        d.ellipse([x0 + w * 0.72, y0 + h * 0.10, x0 + w * 0.88, y0 + h * 0.30],
                  fill=(255, 220, 0))
        d.line([x0 + w * 0.10, y0 + h * 0.70, x0 + w * 0.90, y0 + h * 0.70],
               fill=(255, 255, 255), width=2)
        d.line([x0 + w * 0.20, y0 + h * 0.82, x0 + w * 0.80, y0 + h * 0.82],
               fill=(255, 255, 255), width=2)
    elif kind == "football":
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(90, 170, 90))
        d.line([x0 + w * 0.05, y0 + h * 0.55, x0 + w * 0.95, y0 + h * 0.55],
               fill=(255, 255, 255), width=2)
        d.ellipse([x0 + w * 0.40, y0 + h * 0.55, x0 + w * 0.60, y0 + h * 0.75],
                  fill=(255, 255, 255), outline=INK, width=1)
        d.polygon([(x0 + w * 0.46, y0 + h * 0.60), (x0 + w * 0.54, y0 + h * 0.60),
                   (x0 + w * 0.50, y0 + h * 0.68)], fill=INK)
        d.rectangle([x0 + w * 0.10, y0 + h * 0.10, x0 + w * 0.30, y0 + h * 0.42],
                    fill=(200, 30, 30))
        d.rectangle([x0 + w * 0.70, y0 + h * 0.10, x0 + w * 0.90, y0 + h * 0.42],
                    fill=(255, 255, 255), outline=INK, width=1)
        d.text((x0 + w * 0.16, y0 + h * 0.20), "7", font=F_HERO_H, fill=(255, 255, 255))
        d.text((x0 + w * 0.76, y0 + h * 0.20), "8", font=F_HERO_H, fill=RED)
    elif kind == "missiles":
        d.rectangle([x0, y0 + h * 0.70, x1, y1], fill=(90, 80, 60))
        for i, (sx, sy) in enumerate([(0.15, 0.15), (0.45, 0.08), (0.70, 0.20)]):
            d.line([x0 + w * sx, y0 + h * sy, x0 + w * (sx + 0.12),
                    y0 + h * (sy + 0.30)], fill=(255, 120, 40), width=4)
            d.ellipse([x0 + w * (sx + 0.10), y0 + h * (sy + 0.28),
                       x0 + w * (sx + 0.16), y0 + h * (sy + 0.38)],
                      fill=(255, 200, 0))
        d.ellipse([x0 + w * 0.30, y0 + h * 0.55, x0 + w * 0.44, y0 + h * 0.72],
                  fill=(255, 140, 0))
        d.ellipse([x0 + w * 0.60, y0 + h * 0.58, x0 + w * 0.70, y0 + h * 0.70],
                  fill=(255, 200, 0))
        d.line([x0 + w * 0.05, y0 + h * 0.80, x0 + w * 0.95, y0 + h * 0.80],
               fill=(255, 255, 255), width=2)
    elif kind == "tennis":
        d.rectangle([x0, y0 + h * 0.55, x1, y1], fill=(60, 140, 80))
        d.rectangle([x0 + w * 0.10, y0 + h * 0.10, x0 + w * 0.90, y0 + h * 0.55],
                    fill=(90, 170, 110), outline=(255, 255, 255), width=2)
        d.line([x0 + w * 0.10, y0 + h * 0.32, x0 + w * 0.90, y0 + h * 0.32],
               fill=(255, 255, 255), width=2)
        d.line([x0 + w * 0.50, y0 + h * 0.10, x0 + w * 0.50, y0 + h * 0.55],
               fill=(255, 255, 255), width=2)
        d.rectangle([x0 + w * 0.08, y0 + h * 0.60, x0 + w * 0.92, y0 + h * 0.66],
                    fill=(40, 40, 40))
        d.line([x0 + w * 0.08, y0 + h * 0.60, x0 + w * 0.92, y0 + h * 0.60],
               fill=(255, 255, 255), width=2)
        d.ellipse([x0 + w * 0.66, y0 + h * 0.18, x0 + w * 0.76, y0 + h * 0.32],
                  fill=(220, 240, 60), outline=INK, width=1)
        d.text((x0 + w * 0.16, y0 + h * 0.68), "15:00 CET", font=F_TAG,
               fill=(255, 255, 255))
    elif kind == "race":
        d.rectangle([x0, y0 + h * 0.45, x1, y1], fill=(120, 120, 120))
        d.rectangle([x0, y0 + h * 0.45, x1, y0 + h * 0.55], fill=(70, 70, 70))
        for i in range(6):
            d.rectangle([x0 + w * (0.05 + i * 0.16), y0 + h * 0.48,
                         x0 + w * (0.11 + i * 0.16), y0 + h * 0.52],
                        fill=(255, 255, 255))
        d.rectangle([x0 + w * 0.20, y0 + h * 0.58, x0 + w * 0.62, y0 + h * 0.78],
                    fill=(200, 30, 30))
        d.rectangle([x0 + w * 0.30, y0 + h * 0.52, x0 + w * 0.50, y0 + h * 0.60],
                    fill=(250, 246, 238), outline=INK, width=1)
        d.ellipse([x0 + w * 0.24, y0 + h * 0.76, x0 + w * 0.32, y0 + h * 0.86],
                  fill=(20, 20, 20))
        d.ellipse([x0 + w * 0.52, y0 + h * 0.76, x0 + w * 0.60, y0 + h * 0.86],
                  fill=(20, 20, 20))
        for r in range(2):
            for c in range(3):
                d.rectangle([x0 + w * (0.78 + c * 0.06), y0 + h * (0.12 + r * 0.08),
                             x0 + w * (0.84 + c * 0.06), y0 + h * (0.20 + r * 0.08)],
                            fill=(20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255))
        d.line([x0 + w * 0.78, y0 + h * 0.12, x0 + w * 0.78, y0 + h * 0.28],
               fill=INK, width=2)


# ---- world map: real lon/lat coastlines (lat +84..-58) ----
N_AMERICA = [(-168, 66), (-160, 58), (-152, 60), (-142, 70), (-128, 70),
             (-114, 68), (-100, 69), (-93, 66), (-90, 61), (-86, 58),
             (-82, 55), (-79, 55), (-77, 59), (-73, 62), (-68, 58),
             (-63, 56), (-59, 50), (-55, 47), (-59, 44), (-65, 44),
             (-69, 41), (-74, 38), (-76, 34), (-80, 31), (-81, 25),
             (-83, 29), (-88, 29), (-91, 20), (-87, 21), (-88, 16),
             (-84, 10), (-79, 8), (-77, 7), (-80, 9), (-85, 12),
             (-90, 14), (-94, 16), (-98, 17), (-103, 19), (-107, 23),
             (-111, 24), (-113, 29), (-116, 33), (-121, 36), (-124, 41),
             (-124, 47), (-128, 51), (-133, 56), (-139, 59), (-147, 60),
             (-153, 58), (-160, 56), (-166, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-53, 68), (-48, 72), (-42, 75), (-34, 76),
             (-26, 73), (-22, 70), (-27, 67), (-36, 64), (-46, 60),
             (-53, 60), (-58, 64)]
S_AMERICA = [(-77, 7), (-74, 11), (-68, 11), (-62, 9), (-56, 6), (-51, 4),
             (-50, 0), (-44, -3), (-35, -8), (-38, -15), (-41, -22),
             (-48, -28), (-54, -34), (-58, -39), (-62, -41), (-66, -46),
             (-68, -52), (-70, -55), (-73, -50), (-73, -40), (-72, -30),
             (-70, -20), (-76, -14), (-80, -6), (-81, 0), (-79, 4), (-77, 7)]
EURASIA = [(-10, 36), (-9, 42), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
           (3, 52), (7, 54), (8, 57), (10, 59), (6, 60), (8, 63), (13, 66),
           (18, 69), (24, 71), (30, 70), (34, 67), (38, 66), (44, 66),
           (50, 68), (56, 69), (62, 70), (68, 72), (74, 73), (80, 73),
           (86, 74), (92, 75), (98, 76), (104, 77), (110, 74), (116, 73),
           (122, 72), (128, 71), (134, 71), (140, 72), (146, 72), (152, 70),
           (158, 69), (164, 68), (170, 67), (176, 66), (179, 66), (177, 64),
           (171, 62), (165, 60), (162, 58), (158, 53), (156, 51), (150, 55),
           (144, 53), (141, 48), (138, 44), (134, 42), (130, 40), (127, 37),
           (129, 34), (126, 36), (122, 38), (120, 34), (121, 30), (119, 26),
           (113, 22), (109, 19), (106, 11), (104, 8), (101, 6), (100, 2),
           (102, 1), (99, 6), (98, 11), (96, 15), (93, 20), (91, 22),
           (88, 22), (85, 20), (81, 16), (80, 12), (78, 8), (76, 10),
           (74, 15), (72, 20), (69, 23), (66, 25), (62, 25), (58, 26),
           (55, 26), (52, 25), (50, 28), (48, 29), (50, 26), (53, 25),
           (56, 26), (59, 23), (58, 20), (55, 17), (52, 15), (48, 14),
           (44, 13), (42, 15), (39, 20), (38, 25), (36, 28), (35, 29),
           (35, 31), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36),
           (22, 38), (20, 39), (18, 40), (16, 40), (16, 38), (15, 40),
           (13, 41), (12, 44), (9, 44), (6, 43), (3, 42), (0, 39),
           (-1, 37), (-3, 36), (-6, 36), (-9, 37), (-10, 36)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 12),
          (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0),
          (12, -2), (13, -6), (12, -12), (13, -17), (12, -22), (14, -28),
          (16, -32), (19, -35), (20, -32), (25, -30), (28, -27), (32, -26),
          (35, -23), (36, -18), (40, -15), (40, -10), (42, -5), (44, 0),
          (46, 2), (48, 5), (51, 10), (48, 11), (44, 11), (40, 12),
          (39, 15), (38, 18), (37, 22), (35, 28), (34, 31), (32, 31),
          (30, 32), (27, 33), (22, 33), (19, 34), (15, 32), (11, 34),
          (10, 37), (8, 37), (5, 37), (0, 36), (-2, 35), (-6, 35)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (48, -23),
              (45, -25), (44, -22), (43, -18), (44, -16)]
AUSTRALIA = [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (140, -17), (136, -15),
             (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
             (118, -20), (114, -22), (113, -22)]
TASMANIA = [(145, -41), (148, -41), (148, -43), (146, -44), (145, -42)]
NEW_ZEALAND = [(167, -45), (170, -42), (173, -40), (175, -38), (178, -38),
               (176, -40), (174, -42), (171, -44), (167, -45)]
BRITAIN = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
           (-1, 51), (-3, 50), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
         (141, 39), (141, 41), (140, 43), (142, 44), (143, 42), (141, 40),
         (139, 38), (137, 36), (135, 34), (132, 33), (130, 31)]
SUMATRA = [(95, 5), (98, 3), (100, 0), (102, -2), (104, -4), (106, -6),
           (104, -5), (101, -2), (99, 1), (96, 4), (95, 5)]
BORNEO = [(109, 1), (111, 3), (114, 4), (117, 6), (119, 2), (117, -1),
          (114, -3), (111, -3), (109, 0), (109, 1)]
JAVA = [(105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (111, -8),
        (107, -8), (105, -7)]
NEW_GUINEA = [(131, -1), (134, -2), (137, -3), (140, -4), (142, -6),
              (144, -8), (141, -8), (138, -7), (135, -5), (132, -3), (131, -1)]

LAND = [N_AMERICA, GREENLAND, S_AMERICA, EURASIA, AFRICA, MADAGASCAR,
        AUSTRALIA, TASMANIA, NEW_ZEALAND, BRITAIN, JAPAN, SUMATRA, BORNEO,
        JAVA, NEW_GUINEA]

MAP_PINS = [(h[0], h[-2], h[-1]) for h in HEROES + MEDIUMS]


def draw_map(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(216, 226, 228))
    mx, my = x1 - x0, y1 - y0

    def P(px, py):
        return (x0 + px / 360.0 * mx, y0 + py / 170.0 * my)

    def LL(lon, lat):
        return (lon + 180.0, (84.0 - lat) * 170.0 / 142.0)

    grid = (175, 190, 198)
    for lon in range(-150, 181, 30):
        gx, _ = P(*LL(lon, 0))
        yy = y0
        while yy < y1:
            d.rectangle([gx - 1, yy, gx + 1, yy + 2], fill=grid)
            yy += 6
    for lat in (60, 30, 0, -30):
        _, gy = P(*LL(0, lat))
        xx = x0
        while xx < x1:
            d.rectangle([xx, gy - 1, xx + 2, gy + 1], fill=grid)
            xx += 6
    land = (178, 196, 158)
    for poly in LAND:
        d.polygon([P(*LL(*p)) for p in poly], fill=land)
    d.rectangle(b, outline=(150, 150, 140), width=1)
    for num, lon, lat in MAP_PINS:
        cx, cy = P(*LL(lon, lat))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=F_SMALL)
        d.text((cx - tw / 2, cy - 6), t, font=F_SMALL, fill=(255, 255, 255))


# ---- page ----
def main():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)

    # masthead: tiny title, giant date (per the 3 reference concepts)
    d.text((12, 8), "THE WORLD IN ONE DAY", font=F_TOP, fill=INK)
    counts = "35 STORIES · 5 REGIONS · ALL FROM SUNDAY 29 NOVEMBER 2026"
    cw_counts = d.textlength(counts, font=F_TOP)
    d.text((1012 - cw_counts, 8), counts, font=F_TOP, fill=MUTED)
    d.line([12, 21, 1012, 21], fill=RED, width=2)
    d.text((12, 27), "Sunday 29 November 2026", font=F_DATE_BIG, fill=INK)
    d.text((12, 87),
           "Spain votes in a snap election  ·  Tankers hit by mines in Hormuz  ·  Taiwan's referendum passes 62%",
           font=F_LEDE, fill=RED)
    d.line([12, 111, 1012, 111], fill=RED, width=3)

    # stat band: big number + small caption, 6 cells
    cell = 1000 / 6
    for i, (num, cap) in enumerate(STATS):
        cx_cell = 12 + cell * i + cell / 2
        nw = d.textlength(num, font=F_STAT_N)
        d.text((cx_cell - nw / 2, 119), num, font=F_STAT_N, fill=RED)
        cw_cap = d.textlength(cap, font=F_STAT_C)
        d.text((cx_cell - cw_cap / 2, 145), cap, font=F_STAT_C, fill=MUTED)
        if i:
            d.line([12 + cell * i, 117, 12 + cell * i, 157], fill=LINE, width=1)
    d.line([12, 159, 1012, 159], fill=LINE, width=1)

    # region chips: solid colours, white text (per the reference concepts)
    x = 12
    for name, n, c in REGIONS:
        t = f"{name} {n}"
        w = d.textlength(t, font=F_CHIP) + 12
        d.rounded_rectangle([x, 165, x + w, 187], radius=8, fill=c)
        d.text((x + 6, 170), t, font=F_CHIP, fill=(255, 255, 255))
        x += w + 6

    # UTC strip: navy bar, white text
    d.rectangle([12, 193, 1012, 213], fill=NAVY)
    uw = d.textlength(UTC_STRIP, font=F_UTC)
    d.text(((1024 - uw) / 2, 197), UTC_STRIP, font=F_UTC, fill=(255, 255, 255))

    # heroes: 3 cards, 324 x 270 at y 219
    for i, (num, mark, head, body, why, src, tag, scene, kicker, place,
            _lon, _lat) in enumerate(HEROES):
        cx = 12 + i * 338
        cy, cw, ch = 219, 324, 270
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=1)
        draw_scene(d, (cx + 1, cy + 1, cx + cw - 1, cy + 84), scene)
        draw_badge(d, cx + 18, cy + 18, num)
        kw = d.textlength(kicker, font=F_KICK)
        d.text((cx + (cw - kw) / 2, cy + 88), kicker, font=F_KICK, fill=INK)
        d.text((cx + 10, cy + 106), place, font=F_CITY, fill=RED)
        mw = d.textlength(mark, font=F_MARK) + 10
        draw_mark(d, cx + cw - 10 - mw, cy + 104, mark)
        lines = fit_text(d, head, F_HERO_H, cw - 20, 2)
        yy = cy + 122
        for ln in lines:
            d.text((cx + 10, yy), ln, font=F_HERO_H, fill=INK)
            yy += 22
        lines = fit_text(d, body, F_HERO_B, cw - 20, 2)
        yy = cy + 168
        for ln in lines:
            d.text((cx + 10, yy), ln, font=F_HERO_B, fill=(60, 60, 60))
            yy += 15
        d.text((cx + 10, cy + 202), "WHY IT MATTERS", font=F_WHY_L, fill=RED)
        lines = fit_text(d, why, F_WHY, cw - 20, 2)
        yy = cy + 214
        for ln in lines:
            d.text((cx + 10, yy), ln, font=F_WHY, fill=(60, 60, 60))
            yy += 13
        d.text((cx + 10, cy + ch - 12), src, font=F_SRC, fill=MUTED)

    # mediums: 2 rows x 5 cols, 192 x 132
    for i, (num, mark, head, body, src, tag, scene, place, _lon, _lat) in enumerate(MEDIUMS):
        r, c = divmod(i, 5)
        cx = 12 + c * 200
        cy = 497 + r * 140
        cw, ch = 192, 132
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=LINE, width=1)
        draw_scene(d, (cx + 1, cy + 1, cx + cw - 1, cy + 56), scene)
        draw_badge(d, cx + 14, cy + 14, num)
        tw = d.textlength(tag, font=F_TAG_SC) + 10
        d.rectangle([cx + cw - 6 - tw, cy + 4, cx + cw - 6, cy + 18], fill=GOLD)
        d.text((cx + cw - 6 - tw + 5, cy + 6), tag, font=F_TAG_SC, fill=(60, 40, 0))
        d.text((cx + 6, cy + 60), place, font=F_CITY_M, fill=RED)
        mw = d.textlength(mark, font=F_MARK) + 10
        draw_mark(d, cx + cw - 6 - mw, cy + 58, mark)
        lines = fit_text(d, head, F_MED_H, cw - 12, 2)
        yy = cy + 76
        for ln in lines:
            d.text((cx + 6, yy), ln, font=F_MED_H, fill=INK)
            yy += 16
        d.text((cx + 6, cy + ch - 12), src, font=F_SRC, fill=MUTED)

    # bottom: ALSO list (left) + map (right)
    d.text((12, 777), "ALSO ON SUNDAY 29 NOVEMBER", font=F_SECT, fill=INK)
    d.line([12, 803, 636, 803], fill=RED, width=2)
    for i, t in enumerate(ALSO):
        col, row = divmod(i, 11)
        ax = 12 + col * 316
        ay = 809 + row * 15
        num_s = f"{14 + i}. "
        d.text((ax, ay), num_s, font=F_ALSO, fill=RED)
        d.text((ax + d.textlength(num_s, font=F_ALSO), ay), t,
               font=F_ALSO, fill=INK)

    d.text((648, 777), "WHERE IT HAPPENED", font=F_SECT, fill=INK)
    draw_map(d, (648, 801, 1012, 931))
    key1 = "1 MADRID · 2 TAIPEI · 3 KHASAB · 4 KYIV"
    key2 = "5 RIYADH · 6 BERN · 7 VIENNA · 8 JERUSALEM · 9 LAKENHEATH"
    key3 = "10 GAZA · 11 MOE BYE · 12 BOLOGNA · 13 LUSAIL"
    d.text((648, 935), key1, font=F_KEY, fill=MUTED)
    d.text((648, 949), key2, font=F_KEY, fill=MUTED)
    d.text((648, 963), key3, font=F_KEY, fill=MUTED)

    # footer: DATE CHECK in a red box + how sure
    d.rectangle([12, 978, 1012, 1018], fill=CARD, outline=RED, width=2)
    lx = 20
    d.text((lx, 981), "DATE CHECK — ", font=F_FOOT_B, fill=RED)
    lx += d.textlength("DATE CHECK — ", font=F_FOOT_B)
    d.text((lx, 981), DATE_CHECK_1, font=F_FOOT, fill=INK)
    d.text((20, 992), DATE_CHECK_2, font=F_FOOT, fill=INK)
    lx = 20
    d.text((lx, 1003), "HOW SURE", font=F_FOOT_S, fill=INK)
    lx += d.textlength("HOW SURE  ", font=F_FOOT_S)
    for mark, c in [("OFFICIAL", NAVY), ("CONFIRMED", GREEN),
                    ("REPORTED", AMBER), ("CLAIM", RED)]:
        d.rectangle([lx, 1005, lx + 8, 1013], fill=c)
        lx += 11
        d.text((lx, 1003), mark, font=F_FOOT_S, fill=INK)
        lx += d.textlength(mark + "   ", font=F_FOOT_S)
    d.text((lx, 1003), "CONFIRMED = official count · OFFICIAL = attributed · "
           "REPORTED = the day's wires · CLAIM = one side's word",
           font=F_FOOT_S, fill=MUTED)

    im.save("entry.png")
    print("saved entry.png")
    if TRUNC:
        print("TRUNCATED:")
        for t in TRUNC:
            print(" ", t)
    else:
        print("truncation: 0")


if __name__ == "__main__":
    main()
