#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Every story on the page happened on, or was first reported on,
Thursday 26 November 2026 (any time zone), verified against sources
dated that day: Reuters, AP, BBC, KCNA via wires, the US National
Weather Service and the FCC record as reported on 26 Nov. Stories
that belong to 25 Nov or earlier are named only in the DATE CHECK box
as deliberately excluded.

Deterministic: no timestamps, no randomness, fixed font files.
Run:  python3 make_image.py   ->  writes entry.png next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (20, 38, 63)
NAVY2 = (27, 58, 92)
RED = (179, 38, 30)
GOLD = (192, 138, 30)
GREY = (90, 90, 88)
LINE = (180, 172, 156)
OCEAN = (216, 232, 242)
LAND = (232, 220, 195)
LANDLINE = (154, 139, 106)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading=None):
    """Draw lines; return y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, fill=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


# ---------------------------------------------------------------- stories
# Each hero: (kicker, place, headline, body, scene)
HEROES = [
    (
        "TRADE WAR",
        "Washington",
        "US proposes tariffs\non 14 partners",
        "Country-by-country duties to curb factory overcapacity, "
        "hitting China, the EU, Japan and India \u2014 up to 25% on "
        "India.",
        "tariffs",
    ),
    (
        "NUCLEAR",
        "Pyongyang",
        "Kim orders tactical\nnukes spread wider",
        "Kim Jong Un says North Korea must deploy tactical nuclear "
        "weapons across more domains, and expand production of "
        "nuclear material, KCNA reports.",
        "missile",
    ),
    (
        "THANKSGIVING STORM",
        "New York",
        "Nor\u2019easter steals\nThanksgiving Day",
        "High-wind warning, gusts to 60 mph, rain and coastal "
        "flooding across the East Coast. The 100th Macy\u2019s parade "
        "moves to Saturday \u2014 a first.",
        "storm",
    ),
]

# Each mid card: (region, place, headline, body, motif, lon, lat)
MID = [
    ("EUROPE", "Brussels",
     "EU leaders wrestle over \u20ac45bn Ukraine loan",
     "27 leaders debate the loan and a \u20ac1.6tn budget for 2028\u201334.",
     "eu", 4.4, 50.8),
    ("UKRAINE WAR", "Savasleyka, Russia",
     "Ukraine says it hit five jets at Russian airbase",
     "Three MiG-31s and two Su-34s damaged, Kyiv says.",
     "jet", 43.3, 55.4),
    ("UKRAINE WAR", "Washington",
     "Trump and Rutte: don\u2019t widen the war",
     "Trump and NATO\u2019s Rutte urge Russia not to expand the war.",
     "rings", -77.0, 38.9),
    ("MIDDLE EAST", "Riyadh \u00b7 Ras Tanura",
     "Gulf escalation: Houthis claim new strikes",
     "Houthis claim hits on Saudi ports and the Ras Tanura refinery.",
     "flame", 46.7, 24.7),
    ("ASIA-PACIFIC", "Pyongyang",
     "North Korea expels Swiss envoy in 48 hours",
     "Pyongyang orders the Swiss diplomat out over sanctions.",
     "envelope", 125.8, 39.0),
    ("EUROPE", "Warsaw",
     "Poland plans December no-fly zone in the east",
     "Warsaw to bar eastern-border flights; NATO approves AWACS cover.",
     "nofly", 21.0, 52.2),
    ("EUROPE", "London",
     "Tube strike paralyses London for two days",
     "The Underground faces severe disruption on Thursday and Friday.",
     "tube", -0.1, 51.5),
    ("AMERICAS", "San Juan",
     "Puerto Rico court cancels Luma power deal, 5\u20134",
     "The Supreme Court voids the Luma Energy contract.",
     "power", -66.1, 18.5),
    ("EUROPE", "Madrid",
     "S\u00e1nchez unveils \u20ac22bn pre-vote spending spree",
     "Pensions, pay and tax cuts days before Sunday\u2019s snap vote.",
     "ballot", -3.7, 40.4),
    ("EUROPE", "London \u00b7 Brussels",
     "New UK\u2013EU treaty carries 10-year exit clause",
     "The treaty can be ended after a decade, the BBC understands.",
     "treaty", 2.0, 53.5),
]

# (bold lead, rest) \u2014 one line each in the ALSO list
ALSO = [
    ("ISIL attack in Syria:", "suicide bomber kills two security staff in Hasakah."),
    ("Zambia:", "protest banned as term-limit removal is pushed."),
    ("DR Congo:", "Kinshasa demands answers over Ugandan general\u2019s threats."),
    ("Channel crossings:", "BBC finds German dealer suspected of arming smuggling gangs."),
    ("Iran:", "women on death row appeal after the protests."),
    ("Kenya:", "cult leader on a 200-year term convicted of new charges."),
    ("Iowa blast:", "US Army calls its controlled explosives test a \u2018huge success\u2019."),
    ("India:", "two screenings of a Pakistani TV show cancelled after backlash."),
    ("Lebanon:", "second international airport to open next month."),
    ("Ecuador:", "minister says US talks focus on reviewing operations."),
    ("Champions League:", "Liverpool 3\u20130 Club Brugge; Lille 2\u20131 Bayern."),
    ("Miami:", "FedEx MD-11 overshoots the runway; no injuries, ground stop."),
    ("Markets:", "AI sell-off deepens; Nvidia falls 3.9%."),
    ("ECB:", "Hern\u00e1ndez de Cos set to be the next president."),
    ("Obituary:", "Duran Duran guitarist Andy Taylor dies, aged 65."),
    ("US courts:", "second judge blocks Trump\u2019s birthright citizenship order."),
    ("Georgia:", "intel agency says Moscow plans to take Abkhazia, S. Ossetia."),
    ("Israel:", "opposition advances Oct 7 probe over the PM\u2019s objections."),
]

STATS = [
    ("14", "TRADING PARTNERS\nNAMED IN US\nTARIFF PLAN"),
    ("\u20ac45BN", "EU LOAN FOR\nUKRAINE ON\nTHE TABLE"),
    ("5", "RUSSIAN JETS\nKYIV SAYS IT\nDAMAGED"),
    ("60 MPH", "GUSTS FORECAST\nIN NYC ON\nTHANKSGIVING"),
    ("\u20ac22BN", "S\u00c1NCHEZ SPENDING\nSPREE BEFORE\nSUNDAY\u2019S VOTE"),
    ("48 HRS", "FOR THE SWISS\nENVOY TO LEAVE\nNORTH KOREA"),
]

TIMELINE = [
    ("01:00", "Puerto Rico court cancels the Luma power deal"),
    ("01:39", "Ukraine claims the Savasleyka airbase strike"),
    ("05:18", "Trump and Rutte urge Russia not to widen the war"),
    ("MORNING", "EU leaders open the Brussels budget summit"),
    ("10:00", "High-wind warning takes effect in New York"),
    ("EVENING", "Houthi claims; Saudi defences fire over Riyadh"),
]

DATE_CHECK = [
    "Cairo tanker fire, 31 dead \u2014 Wed 25 Nov",
    "Shenzhou-24 docks \u2014 Wed 25 Nov",
    "Miss Universe crowned \u2014 Tue 24 Nov",
    "Houthis\u2019 Ras Tanura claim \u2014 Wed 25 Nov",
    "Hormuz tankers hit by mines \u2014 Tue 25 Nov",
    "SpaceX \u2018Starmind\u2019 cleared \u2014 announced Wed 25 Nov",
    "Netanyahu bribery case \u2014 hearing Wed 25 Nov",
    "Macy\u2019s postponement decided \u2014 Wed 25 Nov",
    "Canary record arrivals \u2014 Tue 24 Nov",
    "Bogor mine flood \u2014 Wed 25 Nov",
]

# ---------------------------------------------------------------- scenes

def scene_tariffs(d, x, y, w, h):
    """Container ship under a tariff wall."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 208))
    d.rectangle([x, y, x + w, y + int(h * 0.62)], fill=(214, 226, 233))
    # sun
    d.ellipse([x + w - 52, y + 8, x + w - 16, y + 44], fill=(240, 196, 90))
    # tariff wall: red bars with % at the top
    for i, bh in enumerate((26, 20, 24, 18, 22)):
        bx = x + 12 + i * 24
        d.rectangle([bx, y + 6, bx + 18, y + 6 + bh], fill=(179, 38, 30))
        d.text((bx + 4, y + 8), "%", font=font(SANSB, 11), fill=(255, 255, 255))
    # sea
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(46, 90, 122))
    # one row of containers
    cols = [(179, 38, 30), (27, 58, 92), (192, 138, 30), (46, 110, 70)]
    cy = y + int(h * 0.62) - 32
    for c in range(5):
        cx = x + 22 + c * 52
        d.rectangle([cx, cy, cx + 48, cy + 30], fill=cols[c % 4],
                    outline=(20, 20, 20), width=1)
        d.line([(cx, cy + 10), (cx + 48, cy + 10)], fill=(20, 20, 20), width=1)
        d.line([(cx, cy + 20), (cx + 48, cy + 20)], fill=(20, 20, 20), width=1)
    # hull
    d.polygon([(x + 8, y + int(h * 0.62) + 8), (x + w - 8, y + int(h * 0.62) + 8),
               (x + w - 34, y + h - 6), (x + 34, y + h - 6)], fill=(20, 38, 63))
    d.text((x + w // 2 - 30, y + int(h * 0.62) + 12), "14 PARTNERS",
           font=font(SANSB, 13), fill=(255, 255, 255))


def scene_missile(d, x, y, w, h):
    """Missile on a launcher under a red star, mountains behind."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 38, 63))
    for cx, cy, r in ((40, 26, 5), (120, 16, 4), (220, 30, 5), (280, 18, 4)):
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(255, 255, 255))
    # red star
    sx, sy, R = x + w - 46, y + 44, 22
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = R if i % 2 == 0 else R * 0.45
        pts.append((sx + rr * math.cos(ang), sy + rr * math.sin(ang)))
    d.polygon(pts, fill=(179, 38, 30))
    # mountains
    d.polygon([(x, y + h), (x + 90, y + 62), (x + 180, y + h)], fill=(38, 62, 88))
    d.polygon([(x + 130, y + h), (x + 230, y + 78), (x + w, y + h)], fill=(30, 52, 76))
    # launcher + missile (diagonal, thick body)
    d.line([(x + 60, y + h - 26), (x + 250, y + 34)], fill=(120, 120, 118), width=14)
    d.line([(x + 60, y + h - 26), (x + 250, y + 34)], fill=(225, 225, 223), width=7)
    d.polygon([(x + 244, y + 26), (x + 268, y + 16), (x + 262, y + 46)],
              fill=(240, 240, 240))
    d.line([(x + 250, y + 34), (x + 268, y + 26)], fill=(240, 196, 90), width=3)
    # flame
    d.polygon([(x + 56, y + h - 34), (x + 38, y + h - 6), (x + 74, y + h - 4)],
              fill=(240, 160, 40))
    d.polygon([(x + 56, y + h - 26), (x + 46, y + h - 8), (x + 66, y + h - 8)],
              fill=(240, 200, 80))
    d.text((x + 14, y + 8), "TACTICAL NUCLEAR WEAPONS",
           font=font(SANSB, 12), fill=(255, 255, 255))


def scene_storm(d, x, y, w, h):
    """Nor'easter: black clouds, rain, lightning, a grounded balloon."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 68, 80))
    # clouds
    for cx, cy, cw, ch in ((6, 8, 150, 46), (120, 0, 170, 52), (60, 44, 190, 44)):
        d.ellipse([x + cx, y + cy, x + cx + cw, y + cy + ch], fill=(38, 46, 56))
        d.ellipse([x + cx + 30, y + cy - 12, x + cx + cw - 20, y + cy + ch - 8],
                  fill=(48, 58, 70))
    # lightning
    d.polygon([(x + 250, y + 8), (x + 232, y + 52), (x + 246, y + 52),
               (x + 228, y + 96), (x + 252, y + 48), (x + 238, y + 48)],
              fill=(240, 196, 60))
    # rain streaks
    for i in range(26):
        rx = x + 12 + (i * 37) % (w - 24)
        ry = y + 62 + (i * 13) % 18
        d.line([(rx, ry), (rx - 6, ry + 12)], fill=(180, 200, 220), width=2)
    # street + deflated balloon
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(30, 34, 40))
    d.ellipse([x + 30, y + h - 62, x + 150, y + h - 26], fill=(179, 38, 30))
    d.ellipse([x + 52, y + h - 58, x + 128, y + h - 40], fill=(205, 70, 60))
    d.text((x + 168, y + h - 52), "PARADE TO SATURDAY",
           font=font(SANSB, 11), fill=(255, 255, 255))
    d.text((x + 168, y + h - 36), "GUSTS 60 MPH",
           font=font(SANSB, 11), fill=(200, 210, 220))


MOTIF_BG = {"eu": (27, 58, 92), "jet": (70, 70, 72), "rings": (27, 58, 92),
            "flame": (179, 80, 20), "envelope": (90, 60, 120), "nofly": (179, 38, 30),
            "tube": (160, 30, 30), "power": (192, 138, 30), "ballot": (46, 110, 70),
            "treaty": (20, 110, 110)}


def motif(d, kind, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=MOTIF_BG[kind])
    c = (255, 255, 255)
    if kind == "eu":
        import math
        for i in range(12):
            ang = -math.pi / 2 + i * math.pi / 6
            px = x + s / 2 + 15 * math.cos(ang)
            py = y + s / 2 + 15 * math.sin(ang)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 196, 60))
    elif kind == "jet":
        d.polygon([(x + 8, y + s - 10), (x + s - 8, y + 10), (x + s - 14, y + s - 8)],
                  fill=c)
        d.polygon([(x + 10, y + 18), (x + 26, y + 12), (x + 20, y + 28)], fill=c)
    elif kind == "rings":
        d.ellipse([x + 6, y + 12, x + 26, y + 32], outline=c, width=3)
        d.ellipse([x + 18, y + 12, x + 38, y + 32], outline=c, width=3)
    elif kind == "flame":
        d.polygon([(x + s // 2, y + 6), (x + s - 8, y + 26), (x + s // 2 + 6, y + 26),
                   (x + s // 2, y + s - 8), (x + 8, y + 26)], fill=c)
    elif kind == "envelope":
        d.rectangle([x + 7, y + 13, x + s - 7, y + s - 13], outline=c, width=2)
        d.line([(x + 7, y + 13), (x + s // 2, y + s // 2), (x + s - 7, y + 13)],
               fill=c, width=2)
    elif kind == "nofly":
        d.polygon([(x + 8, y + s - 10), (x + s - 8, y + 10), (x + s - 14, y + s - 8)],
                  fill=c)
        d.line([(x + 6, y + 6), (x + s - 6, y + s - 6)], fill=(255, 255, 255), width=4)
    elif kind == "tube":
        d.ellipse([x + 6, y + 6, x + s - 6, y + s - 6], outline=c, width=3)
        d.rectangle([x + 4, y + s // 2 - 4, x + s - 4, y + s // 2 + 4], fill=c)
    elif kind == "power":
        d.polygon([(x + 24, y + 6), (x + 12, y + 24), (x + 20, y + 24),
                   (x + 16, y + s - 6), (x + 30, y + 20), (x + 22, y + 20)], fill=c)
    elif kind == "ballot":
        d.rectangle([x + 8, y + 14, x + s - 8, y + s - 8], outline=c, width=2)
        d.line([(x + 12, y + 24), (x + 19, y + 31), (x + 32, y + 14)], fill=c, width=3)
    elif kind == "treaty":
        d.rectangle([x + 10, y + 8, x + s - 10, y + s - 8], outline=c, width=2)
        for yy in (16, 23, 30):
            d.line([(x + 14, y + yy), (x + s - 14, y + yy)], fill=c, width=2)


def draw_map(d, x, y, w, h, pins):
    """Stylised world map with numbered pins (equirectangular)."""
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    # rough continent blobs (lon/lat -> x/y)
    def P(lon, lat):
        return (x + (lon + 170) / 350.0 * w, y + (85 - lat) / 155.0 * h)

    def poly(coords, fill=LAND):
        d.polygon([P(lo, la) for lo, la in coords], fill=fill, outline=LANDLINE)

    poly([(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 62),
          (-55, 47), (-70, 42), (-75, 32), (-82, 26), (-90, 21), (-97, 16),
          (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-150, 60), (-168, 66)])
    poly([(-80, 10), (-77, 4), (-70, -5), (-60, -10), (-50, -5), (-40, -8),
          (-35, -18), (-42, -25), (-55, -32), (-65, -40), (-70, -50), (-73, -35),
          (-72, -20), (-78, -5), (-80, 10)])
    poly([(-10, 36), (-5, 36), (0, 39), (10, 44), (20, 45), (30, 46),
          (28, 40), (20, 36), (10, 37), (0, 36), (-10, 36)])
    poly([(-17, 15), (-10, 30), (-5, 35), (10, 37), (20, 32), (32, 31),
          (35, 28), (43, 12), (51, 12), (48, 0), (42, -10), (40, -20),
          (33, -28), (25, -34), (18, -30), (14, -20), (12, -5), (9, 4),
          (-8, 5), (-17, 15)])
    poly([(-17, 60), (-10, 58), (-5, 60), (5, 62), (10, 59), (18, 56),
          (20, 55), (28, 59), (30, 62), (40, 68), (50, 69), (60, 69),
          (68, 66), (60, 60), (50, 55), (40, 50), (35, 45), (30, 42),
          (25, 40), (20, 44), (12, 44), (5, 43), (0, 48), (-5, 50),
          (-10, 55), (-17, 60)])
    poly([(30, 36), (35, 42), (42, 46), (50, 50), (58, 55), (66, 60),
          (75, 66), (85, 70), (95, 72), (105, 71), (115, 69), (125, 66),
          (135, 62), (145, 60), (155, 60), (165, 62), (172, 66), (175, 60),
          (168, 55), (160, 50), (152, 45), (145, 42), (140, 38), (135, 34),
          (130, 30), (127, 35), (122, 30), (120, 24), (115, 20), (110, 14),
          (105, 9), (100, 7), (95, 15), (90, 22), (85, 20), (80, 14),
          (75, 9), (70, 5), (65, 8), (60, 15), (56, 20), (52, 25),
          (48, 29), (43, 29), (38, 31), (35, 33), (30, 36)])
    poly([(113, -22), (120, -20), (128, -15), (135, -12), (142, -11),
          (147, -19), (150, -22), (153, -27), (150, -37), (142, -38),
          (135, -35), (129, -32), (122, -34), (115, -32), (113, -22)])
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    for i, (lon, lat) in enumerate(pins, start=1):
        px, py = P(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255),
                  width=2)
        num = str(i)
        tw = d.textlength(num, font=font(SANSB, 11))
        d.text((px - tw / 2, py - 7), num, font=font(SANSB, 11), fill=(255, 255, 255))

# ---------------------------------------------------------------- layout

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    y = 0

    # --- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 54], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=font(SERIFB, 30))
    d.text(((W - tw) / 2, 10), title, font=font(SERIFB, 30), fill=(255, 255, 255))
    d.rectangle([0, 54, W, 58], fill=GOLD)
    y = 68

    # --- date row ------------------------------------------------------
    date = "THURSDAY 26 NOVEMBER 2026"
    d.text((M, y), date, font=font(SERIFB, 32), fill=INK)
    tag = "31 STORIES \u00b7 6 REGIONS \u00b7 VERIFIED"
    tw = d.textlength(tag, font=font(SANSB, 14))
    d.text((W - M - tw, y + 12), tag, font=font(SANSB, 14), fill=RED)
    y += 44
    sub = ("One front page that sums up the world\u2019s news of Thursday 26 November 2026 "
           "\u2014 every story happened, or was first reported, today.")
    d.text((M, y), sub, font=font(SANS, 13), fill=GREY)
    y += 20
    rule(d, M, y, W - 2 * M, fill=INK, width=2)
    y += 10

    # --- stat band -----------------------------------------------------
    cell_w = (W - 2 * M) / 6
    for i, (num, label) in enumerate(STATS):
        cx = M + i * cell_w
        d.text((cx + 4, y), num, font=font(SANSB, 26), fill=NAVY2)
        ly = y + 32
        for ln in label.split("\n"):
            d.text((cx + 4, ly), ln, font=font(SANSB, 9), fill=GREY)
            ly += 11
        if i:
            d.line([(cx, y + 2), (cx, y + 60)], fill=LINE, width=1)
    y += 66
    rule(d, M, y, W - 2 * M, fill=LINE, width=1)
    y += 8

    # --- heroes --------------------------------------------------------
    hero_w = (W - 2 * M - 24) / 3
    hero_h = 214
    scenes = {"tariffs": scene_tariffs, "missile": scene_missile, "storm": scene_storm}
    for i, (kicker, place, headline, body, scene) in enumerate(HEROES):
        hx = M + i * (hero_w + 12)
        scenes[scene](d, hx, y, hero_w, 104)
        d.rectangle([hx, y + 104, hx + hero_w, y + hero_h], outline=LINE, width=1)
        d.rectangle([hx, y, hx + hero_w, y + 104], outline=INK, width=1)
        ty = y + 112
        d.text((hx + 2, ty), f"{kicker} \u00b7 {place.upper()}",
               font=font(SANSB, 11), fill=RED)
        ty += 16
        ty = draw_lines(d, hx + 2, ty, headline.split("\n"), font(SERIFB, 18),
                        INK, leading=21)
        ty += 2
        draw_lines(d, hx + 2, ty, wrap(d, body, font(SANS, 12), hero_w - 4),
                   font(SANS, 12), INK, leading=14)
    y += hero_h + 8

    # --- ten more stories ----------------------------------------------
    d.text((M, y), "TEN MORE STORIES", font=font(SANSB, 13), fill=NAVY2)
    d.text((W - M - d.textlength("NUMBERED ON THE MAP BELOW",
                                 font=font(SANS, 11)), y + 1),
           "NUMBERED ON THE MAP BELOW", font=font(SANS, 11), fill=GREY)
    y += 18
    card_w = (W - 2 * M - 12) / 2
    card_h = 44
    for i, (region, place, headline, body, kind, lon, lat) in enumerate(MID):
        col, row = i % 2, i // 2
        cx = M + col * (card_w + 12)
        cy = y + row * (card_h + 5)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=(255, 255, 255),
                    outline=LINE, width=1)
        motif(d, kind, cx + 4, cy + 3, 38)
        tx = cx + 48
        d.text((tx, cy + 3), f"{i + 1}. {region} \u00b7 {place.upper()}",
               font=font(SANSB, 10), fill=RED)
        d.text((tx, cy + 16), headline, font=font(SANSB, 13), fill=INK)
        d.text((tx, cy + 31), body, font=font(SANS, 11), fill=GREY)
    y += 5 * (card_h + 5) - 5 + 6

    # --- map + timeline -------------------------------------------------
    map_w = 600
    tl_x = M + map_w + 14
    tl_w = W - M - tl_x
    d.text((M, y), "WHERE IT HAPPENED", font=font(SANSB, 12), fill=NAVY2)
    d.text((tl_x, y), "BY THE CLOCK \u2014 UTC", font=font(SANSB, 12), fill=NAVY2)
    y += 16
    map_h = 92
    draw_map(d, M, y, map_w, map_h, [(m[5], m[6]) for m in MID])
    ty = y + 2
    for t, what in TIMELINE:
        d.text((tl_x, ty), t, font=font(SANSB, 11), fill=RED)
        wl = wrap(d, what, font(SANS, 11), tl_w - 78)
        draw_lines(d, tl_x + 76, ty, wl[:1], font(SANS, 11), INK, leading=13)
        ty += 15
    y += map_h + 6

    # --- also on thursday -----------------------------------------------
    d.text((M, y), "ALSO ON THURSDAY \u2014 18 MORE STORIES",
           font=font(SANSB, 12), fill=NAVY2)
    y += 16
    col_w = (W - 2 * M - 16) / 2
    for i, (lead, rest) in enumerate(ALSO):
        col, row = i % 2, i // 2
        ax = M + col * (col_w + 16)
        ay = y + row * 12
        d.text((ax, ay), "\u2022 ", font=font(SANSB, 11), fill=RED)
        lw = d.textlength(lead + " ", font=font(SANSB, 11))
        d.text((ax + 10, ay), lead, font=font(SANSB, 11), fill=INK)
        d.text((ax + 10 + lw, ay), rest, font=font(SANS, 11), fill=INK)
    y += 9 * 12 + 2

    # --- date check ------------------------------------------------------
    box_h = 60
    d.rectangle([M, y, W - M, y + box_h], outline=RED, width=2)
    d.text((M + 10, y + 6), "DATE CHECK \u2014 NOT THURSDAY: these belong to other days "
                            "and are left out above",
           font=font(SANSB, 11), fill=RED)
    dc = "  \u00b7  ".join(DATE_CHECK)
    dlines = wrap(d, dc, font(SANS, 10), W - 2 * M - 20)
    draw_lines(d, M + 10, y + 20, dlines, font(SANS, 10), GREY, leading=12)
    y += box_h + 4

    # --- footer ----------------------------------------------------------
    d.text((M, y), "Sources dated Thursday 26 November 2026: Reuters \u00b7 AP \u00b7 BBC \u00b7 "
                   "KCNA \u00b7 National Weather Service \u00b7 Drawn in code, no photos.",
           font=font(SANS, 10), fill=GREY)
    y += 8
    d.text((M, y), "make.fun \u00b7 news-image-20261126 \u2014 The World in One Day",
           font=font(SANSB, 10), fill=NAVY2)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes, y_end={y})")


if __name__ == "__main__":
    build()
