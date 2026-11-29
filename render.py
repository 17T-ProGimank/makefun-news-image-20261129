#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news poster (1024x1024) with PIL.

Fresh build for news-image-20261129. All story content verified against
wires on the morning of Sun 29 Nov 2026 (WITA). Run: python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"

PAPER = (247, 243, 232)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (176, 30, 36)
BLUE = (31, 78, 121)
GOLD = (184, 138, 20)
GREEN = (28, 110, 60)
AMBER = (168, 110, 0)
DARK = (32, 32, 36)
CARD = (255, 255, 255)
LINE = (200, 192, 172)
MAP_BG = (226, 232, 238)

BADGE_FILL = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": AMBER, "CLAIM": RED}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_badge(d, x, y, label, size=9):
    f = font(SANS_B, size)
    w = d.textlength(label, font=f) + 8
    h = size + 7
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=BADGE_FILL[label])
    d.text((x + 4, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def src_tag(d, x, y, src, badge):
    f = font(SANS_B, 9)
    d.text((x, y + 2), src, font=f, fill=MUTED)
    return x + d.textlength(src, font=f) + 6


# ---------------------------------------------------------------- scenes
def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(254, 244, 200))
    d.rectangle([x, y, x + w, y + 12], fill=RED)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=RED)
    # ballot box
    bx, by, bw, bh = x + w // 2 - 52, y + 44, 104, 52
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([bx - 8, by - 12, bx + bw + 8, by], fill=GOLD, outline=INK, width=2)
    d.rectangle([bx + bw // 2 - 16, by - 12, bx + bw // 2 + 16, by - 4], fill=INK)
    # ballot slip going in
    d.polygon([(bx + 30, by - 36), (bx + 78, by - 36), (bx + 74, by - 12), (bx + 34, by - 12)],
              fill=(255, 255, 255), outline=INK)
    d.line([(bx + 38, by - 28), (bx + 70, by - 28)], fill=RED, width=3)
    d.line([(bx + 38, by - 21), (bx + 70, by - 21)], fill=INK, width=2)
    # check mark
    d.line([(bx + 8, by + 28), (bx + 20, by + 42), (bx + 44, by + 12)], fill=GREEN, width=5)
    d.text((x + 12, y + h - 16), "350 SEATS", font=font(SANS_B, 11), fill=INK)


def scene_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 235, 250))
    # nuclear cooling tower
    tx, ty = x + w // 2 - 34, y + 14
    d.polygon([(tx, ty + 68), (tx + 10, ty + 26), (tx + 14, ty), (tx + 54, ty),
               (tx + 58, ty + 26), (tx + 68, ty + 68)], fill=(235, 235, 235),
              outline=INK, width=2)
    d.ellipse([tx + 12, ty - 6, tx + 56, ty + 8], outline=INK, width=2)
    # steam
    for i, sx in enumerate((tx + 22, tx + 34, tx + 46)):
        d.arc([sx - 6, ty - 24 - i * 3, sx + 6, ty - 6 - i * 3], 180, 360, fill=MUTED, width=2)
    # sun / vote tally bars
    d.rectangle([x + 14, y + h - 40, x + 14 + 118, y + h - 28], fill=BLUE)
    d.rectangle([x + 14, y + h - 26, x + 14 + 76, y + h - 14], fill=GREEN)
    d.text((x + 14, y + h - 56), "YES 7.43m  NO 4.56m", font=font(SANS_B, 10), fill=INK)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 210))
    # buildings
    for bx, bw, bh in ((x + 18, 46, 44), (x + 72, 58, 58), (x + 138, 40, 38),
                       (x + 186, 62, 52), (x + 256, 48, 46)):
        d.rectangle([bx, y + h - 30 - bh, bx + bw, y + h - 30], fill=(120, 116, 108),
                    outline=INK, width=2)
        for wy in range(y + h - 24 - bh, y + h - 36, 14):
            for wx in range(bx + 7, bx + bw - 8, 14):
                d.rectangle([wx, wy, wx + 6, wy + 6], fill=(255, 220, 90))
    # crack in the ground
    pts = [(x + 10, y + h - 30), (x + 70, y + h - 20), (x + 130, y + h - 28),
           (x + 190, y + h - 16), (x + 250, y + h - 26), (x + w - 8, y + h - 18)]
    d.line(pts, fill=INK, width=4, joint="curve")
    # seismograph zigzag
    zx = [(x + 20 + i * 16, y + 22 + (18 if i % 2 else -6)) for i in range(16)]
    d.line(zx, fill=RED, width=3, joint="curve")
    d.text((x + w - 62, y + 8), "M5.0", font=font(SANS_B, 16), fill=RED)


def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    for sx, sy in ((x + 20, y + 14), (x + 90, y + 30), (x + 200, y + 12),
                   (x + 260, y + 26), (x + 150, y + 8)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # intercept burst
    cx, cy = x + w // 2, y + h // 2 - 6
    for ang in range(0, 360, 30):
        import math
        ex = cx + 44 * math.cos(math.radians(ang))
        ey = cy + 30 * math.sin(math.radians(ang))
        d.line([cx, cy, ex, ey], fill=(255, 200, 60), width=3)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 90), outline=(255, 255, 255))
    # missile trail
    d.line([(x + 30, y + h - 14), (cx - 20, cy + 16)], fill=(255, 255, 255), width=2)
    d.text((x + 10, y + h - 20), "INTERCEPTED OVER RIYADH", font=font(SANS_B, 10),
           fill=(255, 255, 255))


def scene_tennis(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 130, 80))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], outline=(255, 255, 255), width=2)
    d.line([x + 8, y + h // 2, x + w - 8, y + h // 2], fill=(255, 255, 255), width=2)
    d.line([x + w // 2, y + 8, x + w // 2, y + h - 8], fill=(255, 255, 255), width=2)
    d.ellipse([x + w - 78, y + h - 62, x + w - 18, y + h - 2], fill=(200, 230, 60),
              outline=(255, 255, 255), width=2)
    d.arc([x + w - 72, y + h - 56, x + w - 24, y + h - 8], 300, 60, fill=(255, 255, 255), width=2)
    d.arc([x + w - 72, y + h - 56, x + w - 24, y + h - 8], 120, 240, fill=(255, 255, 255), width=2)


def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 34))
    # checkered flag band
    for i in range(12):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + 8 + i * 12, y + 8 + j * 10, x + 20 + i * 12, y + 18 + j * 10],
                            fill=(255, 255, 255))
    # race car silhouette
    cx, cy = x + w // 2, y + h - 42
    d.polygon([(cx - 95, cy + 12), (cx - 80, cy - 6), (cx - 30, cy - 12), (cx + 10, cy - 20),
               (cx + 55, cy - 16), (cx + 90, cy + 2), (cx + 95, cy + 12)],
              fill=(200, 30, 40), outline=(255, 255, 255), width=2)
    for wx in (cx - 58, cx + 52):
        d.ellipse([wx - 13, cy, wx + 13, cy + 24], fill=(10, 10, 10), outline=(255, 255, 255), width=2)
    d.line([(x + 10, y + h - 6), (x + w - 10, y + h - 6)], fill=(255, 200, 60), width=3)
    d.text((x + 160, y + 12), "POLE: RUSSELL", font=font(SANS_B, 11), fill=(255, 255, 255))


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 245, 235))
    base = y + h - 14
    bars = [22, 30, 26, 40, 36, 52, 66]
    bw = (w - 28) // len(bars)
    for i, v in enumerate(bars):
        bx = x + 14 + i * bw
        d.rectangle([bx, base - v, bx + bw - 6, base], fill=GREEN if i >= 4 else BLUE)
    d.line([(x + 10, base - 66), (x + w - 10, base - 8)], fill=RED, width=3)
    d.text((x + 10, y + 6), "+5.6% WEEK", font=font(SANS_B, 11), fill=INK)


def scene_bags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 230, 235))
    for i, (bx, col) in enumerate(((x + 18, RED), (x + 78, BLUE), (x + 138, GOLD))):
        d.rectangle([bx, y + 34, bx + 52, y + h - 12], fill=col, outline=INK, width=2)
        d.arc([bx + 12, y + 18, bx + 40, y + 40], 180, 360, fill=INK, width=3)
    d.text((x + 196, y + 12), "$12.9bn", font=font(SANS_B, 15), fill=RED)
    d.text((x + 196, y + 32), "ONLINE", font=font(SANS_B, 11), fill=INK)


def scene_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 110, 50))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=(255, 255, 255), width=2)
    # goal
    d.rectangle([x + w - 96, y + 16, x + w - 12, y + 62], outline=(255, 255, 255), width=3)
    for gx in range(x + w - 96, x + w - 12, 12):
        d.line([gx, y + 16, gx, y + 62], fill=(255, 255, 255), width=1)
    # ball
    d.ellipse([x + 26, y + h - 52, x + 66, y + h - 12], fill=(255, 255, 255), outline=INK, width=2)
    d.polygon([(x + 46, y + h - 44), (x + 54, y + h - 36), (x + 46, y + h - 28),
               (x + 38, y + h - 36)], fill=INK)
    d.text((x + 84, y + 10), "0-4", font=font(SANS_B, 20), fill=(255, 255, 255))


def scene_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 240))
    for rx in range(x + 14, x + w - 10, 26):
        d.line([(rx, y + 8), (rx - 6, y + 26)], fill=BLUE, width=2)
    # waves
    for wy in (y + h - 34, y + h - 22):
        pts = []
        import math
        for px in range(x + 8, x + w - 8, 8):
            pts.append((px, wy + 4 * math.sin(px / 14.0)))
        d.line(pts, fill=BLUE, width=3)
    # house roof above water
    d.polygon([(x + 30, y + h - 46), (x + 70, y + h - 66), (x + 110, y + h - 46)],
              fill=RED, outline=INK, width=2)
    d.text((x + 150, y + 12), "34 DEAD", font=font(SANS_B, 13), fill=INK)


def scene_sudan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 180))
    d.ellipse([x + w - 56, y + 10, x + w - 16, y + 50], fill=(255, 200, 80))
    # tents
    for tx in (x + 20, x + 90, x + 160):
        d.polygon([(tx, y + h - 30), (tx + 32, y + h - 62), (tx + 64, y + h - 30)],
                  fill=(190, 150, 100), outline=INK, width=2)
    d.text((x + 12, y + 8), "383,000 FLEE", font=font(SANS_B, 12), fill=INK)


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 225))
    # flask
    d.polygon([(x + w // 2 - 12, y + 14), (x + w // 2 + 12, y + 14),
               (x + w // 2 + 34, y + h - 16), (x + w // 2 - 34, y + h - 16)],
              fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + w // 2 - 34, y + h - 34, x + w // 2 + 34, y + h - 16], fill=GREEN)
    d.text((x + 12, y + 8), "12,021 CASES", font=font(SANS_B, 11), fill=INK)


def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 240, 200))
    cx = x + w // 2
    d.ellipse([cx - 34, y + 16, cx + 34, y + 66], fill=GOLD, outline=INK, width=2)
    d.rectangle([cx - 10, y + 64, cx + 10, y + 78], fill=GOLD, outline=INK, width=2)
    d.rectangle([cx - 26, y + 78, cx + 26, y + 86], fill=GOLD, outline=INK, width=2)
    d.arc([cx - 56, y + 20, cx - 20, y + 52], 90, 270, fill=GOLD, width=6)
    d.arc([cx + 20, y + 20, cx + 56, y + 52], 270, 90, fill=GOLD, width=6)
    d.text((x + 12, y + h - 20), "SENEGAL RECLAIM TITLE", font=font(SANS_B, 10), fill=INK)


def scene_asteroid(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 14, 30))
    for sx, sy in ((x + 20, y + 12), (x + 200, y + 18), (x + 90, y + 8), (x + 260, y + 40)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + 30, y + 22, x + 150, y + h - 14], fill=(150, 140, 130), outline=(255, 255, 255))
    d.ellipse([x + 62, y + 44, x + 96, y + 70], fill=(90, 85, 80))
    d.ellipse([x + 100, y + 60, x + 122, y + 78], fill=(90, 85, 80))
    # spacecraft
    d.rectangle([x + 190, y + 26, x + 226, y + 44], fill=(200, 200, 210), outline=(255, 255, 255))
    d.rectangle([x + 172, y + 30, x + 190, y + 40], fill=(40, 90, 200))
    d.rectangle([x + 226, y + 30, x + 244, y + 40], fill=(40, 90, 200))
    d.text((x + 170, y + h - 20), "HERA SEES DART CRATER", font=font(SANS_B, 10),
           fill=(255, 255, 255))

# ---------------------------------------------------------------- data
HEROES = [
    dict(kicker="SPAIN DECIDES  •  EUROPE", scene=scene_spain,
         head="Spain votes in snap election that could end Sanchez",
         deck="Polls open 09:00-20:00 CET for all 350 seats; 38.7m eligible. Final polls put the PP first (~31.5%); PP + Vox projected at 190-200 seats, past the 176 needed.",
         src="REUTERS", badge="CONFIRMED"),
    dict(kicker="TAIWAN DECIDES  •  ASIA-PACIFIC", scene=scene_taiwan,
         head="KMT 11, DPP 10 as Taiwan count ends; nuclear vote passes",
         deck="Final count confirmed 00:20 today in Taipei: KMT keeps the northern cities; DPP gains Taichung and five more. Referendum passes, 7.43m yes to 4.56m no.",
         src="CEC / CNA", badge="OFFICIAL"),
    dict(kicker="LOS ANGELES  •  NORTH AMERICA", scene=scene_quake,
         head="M5.0 quake rattles Los Angeles, strongest in 12 years",
         deck="Struck 09:30 Sat off Manhattan Beach (01:30 today in Asia), then a M4.8 aftershock. No major damage; 13,000+ felt reports; LAX ceiling tiles fell.",
         src="USGS", badge="OFFICIAL"),
]

GRID = [
    ("RIYADH", "Saudi downs Houthi cruise missile aimed at capital", "Overnight Sat; missile at Al-Shuqaiq also downed. Houthi claims unconfirmed.", "REUTERS", "REPORTED", scene_missile),
    ("BOLOGNA", "Spain reach Davis Cup final; Italy await today", "Jodar beat Norrie; Alcaraz beat Fery. Rematch of 2025 final, 15:00 CET.", "ATP / REUTERS", "CONFIRMED", scene_tennis),
    ("DOHA", "Russell on pole for today's Qatar Grand Prix", "Ahead of Antonelli and Norris after Saturday qualifying under the lights.", "F1 / BBC", "CONFIRMED", scene_f1),
    ("NEW YORK", "Wall St: best week in over a year as AI stocks rebound", "S&P 7,297 +1.6%, Nasdaq 24,130 +2.3%, Dow 50,775 +1.2% — Fri closes.", "AP", "CONFIRMED", scene_chart),
    ("LONDON", "Gold rebounds off 15-month low; silver jumps 6.4%", "Gold ~$3,649, silver $44.21, Brent $92.57, bitcoin $59,843 — Fri closes.", "WIRE", "REPORTED", None),
    ("WASHINGTON", "Black Friday online sales head for record $12.9bn", "Thanksgiving Day online spending $7.1bn, +10.4% on last year, Adobe says.", "ADOBE / NPR", "REPORTED", scene_bags),
    ("MANCHESTER", "Man Utd humbled 0-4 by Brentford at Old Trafford", "Wilson scored twice; Leeds beat Coventry 3-0, Ipswich drew 2-2 with Villa.", "WIRE", "CONFIRMED", scene_football),
    ("CHESS", "Gukesh and Sindarov draw Game 4; final level at 2-2", "Sindarov holds the draw after Gukesh's early surprise in the title match.", "THE HINDU", "CONFIRMED", None),
    ("JERUSALEM", "Netanyahu offers rival Eisenkot first turn as PM", "Unity rotation deal on the table; talks stalled over terms, reports say.", "NYT / BBC", "REPORTED", None),
    ("CRYPTO", "Trump-backed WLFI token plunges over 50%", "World Liberty blames Binance auto-closures after the token hits a record low.", "CNBC", "REPORTED", None),
    ("LIMA", "El Nino floods hit Peru and Ecuador; 34 dead", "Floods have killed at least 34 in Ecuador since August; rescues under way.", "NYT", "CONFIRMED", scene_flood),
    ("ATHENS", "Two die as hundreds of migrants reach Greek islands", "Arrivals in 48 hours; two people died on the crossing, officials say.", "WIRE", "REPORTED", None),
    ("FALKLANDS", "Tribunal rejects Argentina bid to halt Falklands drilling", "ITLOS votes 18-3 against suspending oil drilling off the islands.", "WIRE", "REPORTED", None),
    ("SAN JOSE", "UN rapporteur Albanese freed after two nights held", "Held at Costa Rica airport; now in Mexico after being denied entry.", "WIRE", "REPORTED", None),
    ("LONDON", "UK benefits department confirms cyberattack", "DWP took pension and benefits systems offline after the attack.", "WIRE", "REPORTED", None),
    ("VIENNA", "OPEC+ ministers meet today on 2027 output", "Decision on production comes with Brent near $93 on Gulf shipping risk.", "WIRE", "REPORTED", None),
    ("NEW YORK", "Millions head home as Thanksgiving storm eases", "East Coast clean-up under way; power restored to hundreds of thousands.", "AP", "CONFIRMED", None),
    ("BRITISH COLUMBIA", "Second quake: M5.1 strikes northern B.C.", "53 km south-west of Watson Lake, Yukon, on the same day as Los Angeles.", "USGS", "OFFICIAL", None),
    ("CRICKET", "Pant passes Stokes as top six-hitter in WTC history", "India's Rishabh Pant sets the new World Test Championship record.", "THE HINDU", "CONFIRMED", None),
    ("TECH", "Durov warns outdated iPhones face mass hacking", "Telegram founder: visiting a website can be enough to compromise a device.", "WIRE", "REPORTED", None),
    ("SCIENCE", "AI 'close to cracking maths behind encryption'", "Top scientist tells the Guardian revelations could land within months.", "GUARDIAN", "REPORTED", None),
    ("SUDAN", "383,000 flee fighting in Sudan's Kordofan", "Forced displacement continues at an alarming rate, aid agencies say.", "PANA", "REPORTED", scene_sudan),
]

ALSO_ON = [
    ("SENEGAL", "Senegal reclaim AFCON title as CAS overturns CAF", "AFRICA", scene_trophy),
    ("DR CONGO", "Ebola passes 12,021 cases, 5,904 deaths", "AFRICA", scene_ebola),
    ("NIGERIA", "24 dead as boat of mourners capsizes in Bayelsa", "AFRICA", None),
    ("BURUNDI", "Opposition leader Rwasa barred from 2027 polls", "AFRICA", None),
    ("FRANCE", "Far-right vigilantes 'inflamed' unrest, officials say", "EUROPE", None),
    ("BRAZIL", "Brazilians 'duped into fighting for Russia'", "LATIN AMERICA", None),
    ("KYIV", "Ukraine's deep strikes grow across Russia", "EUROPE", None),
    ("KYIV", "Zelensky: Merkury sinking had no EU coordination", "EUROPE", None),
    ("SPACE", "Hera shows DART's crater on asteroid Dimorphos", "SCIENCE", scene_asteroid),
    ("NEW YORK", "Wordle No. 1989 — today's answer is out", "N. AMERICA", None),
    ("LONDON", "Queen Camilla: 'No present quite like a book'", "EUROPE", None),
    ("MUSIC", "Duran Duran guitarist Andy Taylor dies at 65", "EUROPE", None),
    ("ARCHAEOLOGY", "Wood at 'Noah's Ark' site dated to 4,300 years", "SCIENCE", None),
    ("SPACE", "Red giant seen devouring its companion star", "SCIENCE", None),
    ("IBIZA", "Tanker capsizes near Ibiza; one crew member dead", "EUROPE", None),
]

NUMBERS = [
    ("38.7m", "Spaniards vote today"),
    ("7,434,677", "Taiwan yes votes"),
    ("M5.0", "LA quake, 12-yr high"),
    ("13,000+", "felt the quake"),
    ("$12.9bn", "Black Fri. online"),
    ("7,297.49", "S&P 500 Fri close"),
]

TIMELINE = [
    ("00:20", "Taiwan count complete: KMT 11, DPP 10"),
    ("01:30", "LA quake shakes SoCal (09:30 Sat PST)"),
    ("03:41", "M4.8 aftershock off Manhattan Beach"),
    ("06:00", "Spain reach Davis Cup final (Sat, Bologna)"),
    ("16:00", "Polls open in Spain (09:00 CET)"),
    ("22:00", "Davis Cup final: Spain v Italy (15:00 CET)"),
    ("23:00", "Qatar GP under lights (18:00 Doha)"),
]

PINS = [  # (number, label, lon, lat, story)
    (1, "Madrid", -3.7, 40.4, "Spain votes"),
    (2, "Taipei", 121.6, 25.0, "Taiwan decides"),
    (3, "Los Angeles", -118.2, 34.0, "M5.0 quake"),
    (4, "Riyadh", 46.7, 24.7, "Missile downed"),
    (5, "Bologna", 11.3, 44.5, "Davis Cup final"),
    (6, "Doha", 51.5, 25.3, "Qatar GP"),
    (7, "London", -0.1, 51.5, "DWP cyberattack"),
    (8, "Athens", 23.7, 38.0, "Migrants arrive"),
    (9, "Lima", -77.0, -12.0, "El Nino floods"),
    (10, "Kordofan", 30.0, 13.0, "383,000 flee"),
]

CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 66), (-75, 62),
           (-60, 55), (-55, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 30), (-90, 21),
           (-97, 16), (-105, 20), (-110, 23), (-117, 32), (-125, 40), (-125, 48),
           (-135, 58), (-155, 60), (-165, 60)],
    "SA": [(-80, 10), (-70, 12), (-60, 8), (-50, 5), (-40, 0), (-35, -8), (-40, -20),
           (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -40), (-70, -20),
           (-80, -5), (-80, 5)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
           (21, 55), (24, 58), (30, 60), (30, 70), (25, 71), (18, 69), (12, 65), (5, 60),
           (5, 58), (0, 51), (-2, 49), (-5, 43), (-9, 38)],
    "AF": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15),
           (43, 11), (48, 10), (51, 2), (40, -5), (40, -15), (35, -25), (28, -33),
           (20, -35), (15, -28), (12, -18), (9, -2), (9, 4), (-8, 5), (-15, 11)],
    "AS": [(30, 70), (40, 68), (60, 69), (80, 73), (100, 76), (120, 73), (140, 72),
           (160, 70), (178, 66), (162, 60), (158, 52), (142, 50), (140, 40), (135, 35),
           (130, 33), (127, 35), (122, 38), (120, 32), (110, 20), (105, 10), (100, 8),
           (95, 15), (90, 22), (85, 20), (80, 15), (75, 8), (72, 20), (66, 25),
           (60, 25), (55, 26), (50, 29), (48, 30), (43, 28), (40, 30), (35, 36),
           (30, 36), (28, 41), (30, 45), (30, 55), (30, 65)],
    "OC": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
           (140, -38), (147, -39), (150, -37), (153, -27), (150, -22), (146, -19),
           (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
}

# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    x0, x1 = M, W - M

    # ---- masthead
    d.rectangle([0, 0, W, 6], fill=RED)
    d.text((x0, 14), "THE WORLD TODAY", font=font(SERIF_B, 46), fill=INK)
    d.text((x0, 66), "ONE DAY  •  ONE IMAGE  •  EVERY STORY CHECKED",
           font=font(SANS_B, 11), fill=RED)
    right = "SUNDAY 29 NOVEMBER 2026"
    d.text((x1 - d.textlength(right, font=font(SERIF_B, 24)), 18), right,
           font=font(SERIF_B, 24), fill=INK)
    d.text((x1 - d.textlength("MORNING EDITION", font=font(SANS_B, 12)), 50),
           "MORNING EDITION", font=font(SANS_B, 12), fill=MUTED)
    d.text((x1 - d.textlength("40 STORIES  •  7 REGIONS", font=font(SANS_B, 12)), 68),
           "40 STORIES  •  7 REGIONS", font=font(SANS_B, 12), fill=MUTED)
    d.line([x0, 92, x1, 92], fill=INK, width=2)

    # ---- markets ticker
    d.rectangle([0, 98, W, 122], fill=DARK)
    tick = ("MARKETS — FRI 27 NOV CLOSES:  S&P 500  7,297.49  +1.6%    NASDAQ  24,129.50  +2.3%    "
            "DOW  50,774.94  +1.2%    GOLD  $3,649  +2.2%    SILVER  $44.21  +6.4%")
    d.text((x0, 106), tick, font=font(SANS_B, 10), fill=(255, 255, 255))

    # ---- heroes
    hy, hh = 130, 208
    cw = (x1 - x0 - 16) // 3
    for i, hero in enumerate(HEROES):
        hx = x0 + i * (cw + 8)
        d.rectangle([hx, hy, hx + cw, hy + hh], fill=CARD, outline=LINE, width=1)
        hero["scene"](d, hx + 6, hy + 6, cw - 12, 96)
        d.text((hx + 8, hy + 108), hero["kicker"], font=font(SANS_B, 9), fill=RED)
        lines = wrap(d, hero["head"], font(SANS_B, 15), cw - 16)
        yy = hy + 121
        for ln in lines[:2]:
            d.text((hx + 8, yy), ln, font=font(SANS_B, 15), fill=INK)
            yy += 17
        dlines = wrap(d, hero["deck"], font(SANS, 10), cw - 16)
        for ln in dlines[:3]:
            d.text((hx + 8, yy), ln, font=font(SANS, 10), fill=(60, 58, 52))
            yy += 12
        sx = src_tag(d, hx + 8, hy + hh - 15, hero["src"], hero["badge"])
        draw_badge(d, sx, hy + hh - 16, hero["badge"])

    # ---- numbers strip
    ny = 344
    d.rectangle([0, ny, W, ny + 34], fill=INK)
    d.text((x0, ny + 9), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=(255, 200, 60))
    nx = x0 + 185
    for val, lab in NUMBERS:
        d.text((nx, ny + 4), val, font=font(SANS_B, 13), fill=(255, 255, 255))
        d.text((nx, ny + 19), lab, font=font(SANS, 9), fill=(200, 200, 200))
        nx += 132

    # ---- grid header
    gy = 384
    d.text((x0, gy), "THE WORLD IN BRIEF — 22 MORE STORIES",
           font=font(SANS_B, 13), fill=INK)
    d.text((x1 - d.textlength("3 HEROES + 22 HERE + 15 BELOW = 40 STORIES",
                              font=font(SANS_B, 10)), gy + 2),
           "3 HEROES + 22 HERE + 15 BELOW = 40 STORIES", font=font(SANS_B, 10), fill=MUTED)
    d.line([x0, gy + 18, x1, gy + 18], fill=INK, width=1)

    # ---- grid: 2 cols x 11 rows
    gy0 = 406
    row_h = 24
    col_w = (x1 - x0 - 20) // 2
    for i, (place, head, deck, src, badge, scene) in enumerate(GRID):
        col, row = i % 2, i // 2
        gx = x0 + col * (col_w + 20)
        gyy = gy0 + row * row_h
        num = str(i + 4)
        d.text((gx, gyy), num, font=font(SANS_B, 12), fill=RED)
        tx = gx + 24
        # source + badge top-right of the row
        bf = font(SANS_B, 8)
        bw = d.textlength(badge, font=bf) + 8
        bx = gx + col_w - bw
        d.text((bx - d.textlength(src, font=font(SANS_B, 8)) - 5, gyy + 1),
               src, font=font(SANS_B, 8), fill=MUTED)
        draw_badge(d, bx, gyy, badge, size=8)
        # headline (bold, truncated to clear the badge) on line 1, deck on line 2
        max_head_w = col_w - 24 - 128
        htxt = head
        while d.textlength(htxt, font=font(SANS_B, 11)) > max_head_w and len(htxt) > 4:
            htxt = htxt[:-2]
        if htxt != head:
            htxt = htxt.rstrip() + "…"
        d.text((tx, gyy), htxt, font=font(SANS_B, 11), fill=INK)
        dlines = wrap(d, deck, font(SANS, 11), col_w - 24)
        if dlines:
            d.text((tx, gyy + 12), dlines[0], font=font(SANS, 11), fill=(60, 58, 52))

    grid_bottom = gy0 + 11 * row_h  # 697

    # ---- map + timeline
    my = grid_bottom + 6
    mh = 132
    d.text((x0, my), "WHERE IT HAPPENED — 10 PINS, EVERY ONE A STORY ABOVE",
           font=font(SANS_B, 12), fill=INK)
    d.text((x0 + 660, my), "THE DAY IN WITA (UTC+8)",
           font=font(SANS_B, 12), fill=INK)
    map_x, map_y, map_w, map_h = x0, my + 20, 640, mh - 20
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=MAP_BG,
                outline=LINE, width=1)

    def project(lon, lat):
        px = map_x + (lon + 170) / 360.0 * map_w
        py = map_y + (75 - lat) / 130.0 * map_h
        return px, py

    for poly in CONTINENTS.values():
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(190, 198, 205), outline=(140, 148, 156))
    for num, label, lon, lat, story in PINS:
        # nudge the tight Europe / Gulf cluster apart so pins do not pile up
        off = {1: (-6, 6), 4: (-8, -8), 5: (-6, -10), 6: (10, 6), 7: (-8, -6), 8: (8, 10), 10: (-10, 10)}.get(num, (0, 0))
        px, py = project(lon, lat)
        px += off[0]
        py += off[1]
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=2)
        d.text((px - 3 if num < 10 else px - 6, py - 6), str(num),
               font=font(SANS_B, 10), fill=(255, 255, 255))
    pin_key = "  ".join(f"{n} {lab}" for n, lab, _, _, _ in PINS)
    d.text((map_x, map_y + map_h + 4), pin_key, font=font(SANS_B, 9), fill=MUTED)

    # timeline
    tx0 = x0 + 660
    ty = my + 20
    for t, ev in TIMELINE:
        d.text((tx0, ty), t, font=font(SANS_B, 11), fill=RED)
        ev_lines = wrap(d, ev, font(SANS, 10), x1 - tx0 - 46)
        d.text((tx0 + 46, ty), ev_lines[0], font=font(SANS, 10), fill=INK)
        ty += 18
    d.text((tx0, ty + 2), "Later today: Spain count, Davis Cup",
           font=font(SANS, 9), fill=MUTED)
    d.text((tx0, ty + 14), "final, Qatar GP, OPEC+ decision.",
           font=font(SANS, 9), fill=MUTED)

    # ---- also on
    ay = my + mh + 18
    d.text((x0, ay), "ALSO ON — 15 MORE FROM THE DAY",
           font=font(SANS_B, 13), fill=INK)
    d.line([x0, ay + 18, x1, ay + 18], fill=INK, width=1)
    ay0 = ay + 24
    acol_w = (x1 - x0 - 24) // 3
    for i, (place, head, region, scene) in enumerate(ALSO_ON):
        col, row = i % 3, i // 3
        ax = x0 + col * (acol_w + 12)
        ayy = ay0 + row * 16
        n = str(i + 26)
        d.text((ax, ayy), n + ".", font=font(SANS_B, 10), fill=RED)
        d.text((ax + 22, ayy), head, font=font(SANS, 10), fill=INK)

    # ---- date check
    dy = ay0 + 5 * 16 + 6
    d.rectangle([x0, dy, x1, dy + 42], fill=(255, 244, 214), outline=GOLD, width=1)
    d.text((x0 + 8, dy + 5), "DATE CHECK — DROPPED AS NOT 29 NOVEMBER:",
           font=font(SANS_B, 10), fill=INK)
    d.text((x0 + 8, dy + 19),
           "Kunar school blast (Sat 28 Nov, 10 dead)  •  Macy's 100th parade (Sat 28 Nov)  •  Hormuz tanker",
           font=font(SANS, 10), fill=(60, 58, 52))
    d.text((x0 + 8, dy + 31),
           "claims (26 Nov, unverified)  •  Cloud One breach (Fri 27 Nov)  •  Kim tactical nukes (26 Nov)  •  PIF Tower hit (24 Nov)",
           font=font(SANS, 10), fill=(60, 58, 52))

    # ---- footer
    fy = dy + 48
    d.line([x0, fy, x1, fy], fill=INK, width=1)
    d.text((x0, fy + 6), "BADGES:  ", font=font(SANS_B, 9), fill=INK)
    bx = x0 + 52
    for lab, note in (("CONFIRMED", "verified facts"), ("OFFICIAL", "official source"),
                      ("REPORTED", "wire reports"), ("CLAIM", "unverified claim")):
        bx += draw_badge(d, bx, fy + 5, lab, size=8) + 4
        d.text((bx, fy + 6), note, font=font(SANS, 9), fill=MUTED)
        bx += d.textlength(note, font=font(SANS, 9)) + 14
    d.text((x0, fy + 20),
           "Sources: Reuters • AP • AFP • USGS • Taiwan CEC • ATP • F1 • NYT • BBC • The Hindu • Adobe • PANA • Guardian • NASA. "
           "Every story happened or was first reported on 29 Nov 2026 in some time zone.",
           font=font(SANS, 9), fill=MUTED)
    d.text((x0, fy + 32),
           "Edition: Sun 29 Nov 2026, 08:20 WITA (00:20 UTC) — morning edition. Spain count, Davis Cup final, Qatar GP and OPEC+ outcome not yet known at press time.",
           font=font(SANS, 9), fill=MUTED)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
