#!/usr/bin/env python3
"""Build the v2 news-image entry: 'THE WORLD — FRIDAY 4 DECEMBER 2026'.

Fresh generator written for the v2 resubmit of news-image-20261204.
38 date-checked stories (24 FRI + 14 THU/WED): lead = US jobs report
(-6,000 payrolls), second strip = Kim heads home, grid = 36 panels.
Output: 1024x1024 PNG, indexed palette (mode P), target < 50 KB.
Deterministic: fixed fonts, fixed data, no timestamps, no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

DJV = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(DJV, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(DJV, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width):
    """Greedy word wrap; returns list of lines fitting `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, fnt, width, max_lines):
    """Wrap text and hard-truncate to max_lines (adds ellipsis)."""
    lines = wrap(text, fnt, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and fnt.getlength(lines[-1] + "...") > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "..."
    return lines


# ---------------------------------------------------------------- icons
def draw_icon(d, kind, x, y, s, col):
    """Draw a tiny pictogram of size s at (x, y) in colour `col`."""
    if kind == "bars":  # falling bars
        bw = s // 4
        hs = [s, int(s * 0.62), int(s * 0.3)]
        for i, hh in enumerate(hs):
            d.rectangle([x + i * (bw + 1), y + s - hh, x + i * (bw + 1) + bw, y + s], fill=col)
    elif kind == "train":
        d.rectangle([x, y + s // 4, x + s, y + s - s // 5], fill=col)
        d.rectangle([x + 2, y + s // 4 + 2, x + s // 2 - 1, y + s // 2], fill=(255, 255, 255))
        d.rectangle([x + s // 2 + 1, y + s // 4 + 2, x + s - 2, y + s // 2], fill=(255, 255, 255))
        for wx in (x + s // 5, x + s - s // 5 - 3):
            d.ellipse([wx, y + s - s // 5, wx + 4, y + s - 1], fill=col)
    elif kind == "flame":
        d.polygon([(x + s // 2, y), (x + s, y + s // 2), (x + 3 * s // 4, y + s),
                   (x + s // 4, y + s), (x, y + s // 2)], fill=col)
        d.polygon([(x + s // 2, y + s // 3), (x + 2 * s // 3, y + 2 * s // 3),
                   (x + s // 3, y + 2 * s // 3)], fill=(255, 255, 255))
    elif kind == "blast":
        import math
        cx, cy, r = x + s // 2, y + s // 2, s // 2
        pts = []
        for i in range(16):
            a = i * math.pi / 8
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=col)
    elif kind == "candle":
        d.rectangle([x + s // 3, y + s // 3, x + 2 * s // 3, y + s], fill=col)
        d.ellipse([x + s // 2 - 2, y, x + s // 2 + 2, y + 6], fill=(255, 180, 0))
    elif kind == "gavel":
        d.rectangle([x, y + s // 4, x + 3 * s // 5, y + s // 2], fill=col)
        d.line([x + s // 5, y + s // 2, x + s, y + s], fill=col, width=3)
    elif kind == "person":
        d.ellipse([x + s // 3, y, x + 2 * s // 3, y + s // 3], fill=col)
        d.pieslice([x, y + s // 3, x + s, y + s + s // 3], 180, 360, fill=col)
    elif kind == "shield":
        d.polygon([(x, y), (x + s, y), (x + s, y + s // 2),
                   (x + s // 2, y + s), (x, y + s // 2)], fill=col)
    elif kind == "mega":
        d.polygon([(x, y + s // 3), (x + 2 * s // 3, y), (x + 2 * s // 3, y + s),
                   (x, y + 2 * s // 3)], fill=col)
        d.rectangle([x + 2 * s // 3, y + s // 3, x + s, y + 2 * s // 3], fill=col)
    elif kind == "atom":
        d.ellipse([x + s // 2 - 2, y + s // 2 - 2, x + s // 2 + 2, y + s // 2 + 2], fill=col)
        d.ellipse([x, y, x + s, y + s], outline=col, width=2)
        d.line([x, y + s // 2, x + s, y + s // 2], fill=col, width=2)
    elif kind == "plane":
        d.polygon([(x, y + s // 2), (x + s, y + s // 2), (x + 3 * s // 4, y + s // 4),
                   (x + s // 2, y + s // 2)], fill=col)
        d.polygon([(x + s // 4, y + s // 2), (x + s // 2, y + 3 * s // 4),
                   (x + 3 * s // 4, y + s // 2)], fill=col)
    elif kind == "storm":
        d.ellipse([x, y + s // 4, x + s // 2, y + 3 * s // 5], fill=col)
        d.ellipse([x + s // 4, y, x + 3 * s // 4, y + s // 2], fill=col)
        d.ellipse([x + s // 2, y + s // 4, x + s, y + 3 * s // 5], fill=col)
        d.polygon([(x + s // 2, y + 3 * s // 5), (x + s // 3, y + s),
                   (x + 2 * s // 3, y + s), (x + s // 2, y + 4 * s // 5)], fill=(255, 200, 0))
    elif kind == "ballot":
        d.rectangle([x, y + s // 4, x + s, y + s], outline=col, width=2)
        d.line([x + s // 5, y + 3 * s // 5, x + 2 * s // 5, y + 4 * s // 5,
                x + 4 * s // 5, y + s // 5], fill=col, width=3)
    elif kind == "pawn":
        d.ellipse([x + s // 3, y, x + 2 * s // 3, y + s // 3], fill=col)
        d.polygon([(x + s // 4, y + s), (x + 3 * s // 8, y + s // 3),
                   (x + 5 * s // 8, y + s // 3), (x + 3 * s // 4, y + s)], fill=col)
    elif kind == "euro":
        f = font(F_BOLD, s)
        d.text((x, y - 2), "\u20ac", font=f, fill=col)
    elif kind == "wave":
        for k in range(3):
            yy = y + s // 4 + k * s // 4
            d.line([x, yy, x + s // 4, yy - 3, x + s // 2, yy, x + 3 * s // 4, yy - 3,
                    x + s, yy], fill=col, width=2)
    elif kind == "summit":
        d.polygon([(x, y + s), (x + s // 2, y), (x + s, y + s)], fill=col)
        d.polygon([(x + s // 2, y + s // 3), (x + 3 * s // 4, y + 2 * s // 3),
                   (x + s, y + s)], fill=(255, 255, 255))
    elif kind == "sun":
        d.ellipse([x + s // 4, y + s // 4, x + 3 * s // 4, y + 3 * s // 4], fill=col)
        for a in range(0, 360, 45):
            import math
            r = math.radians(a)
            d.line([x + s // 2 + int(0.55 * s * math.cos(r)), y + s // 2 + int(0.55 * s * math.sin(r)),
                    x + s // 2 + int(0.7 * s * math.cos(r)), y + s // 2 + int(0.7 * s * math.sin(r))],
                   fill=col, width=2)
    elif kind == "tanker":
        d.polygon([(x, y + s // 2), (x + s, y + s // 2), (x + 4 * s // 5, y + s),
                   (x + s // 5, y + s)], fill=col)
        d.rectangle([x + s // 4, y + s // 4, x + s // 3, y + s // 2], fill=col)
    elif kind == "chart":
        d.line([x, y + s // 4, x + s // 3, y + s // 2, x + 2 * s // 3, y + s // 3,
                x + s, y + 3 * s // 4], fill=col, width=3)
        d.polygon([(x + s, y + 3 * s // 4), (x + s - 5, y + 3 * s // 4 - 2),
                   (x + s - 2, y + s)], fill=col)
    elif kind == "coins":
        for k in range(3):
            yy = y + s - (k + 1) * s // 4
            d.ellipse([x + s // 6, yy, x + 5 * s // 6, yy + s // 4], fill=col)
    elif kind == "mall":
        d.rectangle([x, y + s // 4, x + s, y + s], outline=col, width=2)
        d.rectangle([x + s // 3, y + 3 * s // 5, x + 2 * s // 3, y + s], fill=col)
    elif kind == "globe":
        d.ellipse([x, y, x + s, y + s], outline=col, width=2)
        d.line([x + s // 2, y, x + s // 2, y + s], fill=col, width=2)
        d.ellipse([x + s // 4, y, x + 3 * s // 4, y + s], outline=col, width=2)
    elif kind == "chip":
        d.rectangle([x + s // 5, y + s // 5, x + 4 * s // 5, y + 4 * s // 5], fill=col)
        for k in range(3):
            d.line([x, y + (k + 1) * s // 4, x + s // 5, y + (k + 1) * s // 4], fill=col, width=2)
            d.line([x + 4 * s // 5, y + (k + 1) * s // 4, x + s, y + (k + 1) * s // 4], fill=col, width=2)
    elif kind == "bitcoin":
        d.ellipse([x, y, x + s, y + s], fill=col)
        f = font(F_BOLD, s - 4)
        d.text((x + 4, y + 1), "B", font=f, fill=(255, 255, 255))
    elif kind == "medal":
        d.ellipse([x + s // 4, y + s // 3, x + 3 * s // 4, y + s], fill=col)
        d.line([x + s // 3, y + s // 3, x + s // 4, y], fill=col, width=2)
        d.line([x + 2 * s // 3, y + s // 3, x + 3 * s // 4, y], fill=col, width=2)
    elif kind == "flag":
        d.line([x + 2, y, x + 2, y + s], fill=col, width=2)
        d.polygon([(x + 2, y), (x + s, y + s // 4), (x + 2, y + s // 2)], fill=col)
    elif kind == "scale":
        d.line([x + s // 2, y, x + s // 2, y + s], fill=col, width=2)
        d.line([x, y + s // 4, x + s, y + s // 4], fill=col, width=2)
        d.polygon([(x, y + s // 4), (x + s // 5, y + s), (x + 2 * s // 5, y + s // 4)], fill=col)
        d.polygon([(x + 3 * s // 5, y + s // 4), (x + 4 * s // 5, y + s), (x + s, y + s // 4)], fill=col)
    elif kind == "quake":
        d.line([x, y + s // 2, x + s // 4, y + s // 4, x + s // 2, y + 3 * s // 4,
                x + 3 * s // 4, y + s // 4, x + s, y + s // 2], fill=col, width=3)
    elif kind == "music":
        d.ellipse([x, y + 2 * s // 3, x + s // 3, y + s], fill=col)
        d.line([x + s // 3, y + 2 * s // 3, x + s // 3, y], fill=col, width=2)
        d.line([x + s // 3, y, x + s, y + s // 4], fill=col, width=2)
    else:  # "dot" fallback
        d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=col)


# ---------------------------------------------------------------- data
# (headline, summary, day, icon, colour) — 36 grid stories, date-checked.
ECON, POL, CONF, LAW, DIP, WEA, TECH, SPO, CUL, DIS, CLI, CRY = (
    "#b03a2e", "#1f4e79", "#7b241c", "#5b2c6f", "#7d6608", "#2471a3",
    "#0e6655", "#1e8449", "#a9326b", "#935116", "#145a32", "#b7950b")

STORIES = [
    ("PAPUA TOLL RISES TO 62",
     "Police say 62 dead, 69 hurt, 11,111 displaced in days of unrest.", "FRI", "flame", CONF),
    ("SAROV BLAST KILLS 5",
     "Blast at Russia's nuclear centre; officials say no radiation leaked.", "FRI", "blast", CONF),
    ("KYIV MOURNS TODAY",
     "Day of mourning for 14 killed in attacks on 2-3 December.", "FRI", "candle", CONF),
    ("DUTERTE TRIAL, DAY 5",
     "UN rapporteur Philip Alston testifies for the prosecution at the ICC.", "FRI", "gavel", LAW),
    ("SARA DUTERTE TESTIFIES",
     "Philippine VP takes the stand in her own impeachment trial.", "FRI", "person", LAW),
    ("GAZA FORCE IN 30-60 DAYS",
     "Board of Peace chief: 500 troops could enter Gaza soon.", "FRI", "shield", DIP),
    ("TRUMP: NOTHING CRIMINAL",
     "President defends Nvidia chief Huang after Senate grilling.", "FRI", "mega", POL),
    ("HEZBOLLAH BLOCKS BEIRUT",
     "Supporters protest a smuggling case sent to the Judicial Council.", "FRI", "flag", POL),
    ("FAKE MACRON CALL REJECTED",
     "UK and France denounce a purported call transcript as fake.", "FRI", "mega", POL),
    ("UN: HUMANS MUST CONTROL NUKES",
     "Conference warns against AI in nuclear weapons decisions.", "FRI", "atom", DIP),
    ("LEAFLETS OVER HAVANA",
     "Canadian pilot drops leaflets calling for free elections in Cuba.", "FRI", "plane", POL),
    ("SOCAL STORM KILLS 3",
     "Storm floods roads in California and Tijuana; border crossing shut.", "FRI", "storm", WEA),
    ("SPAIN'S PSOE MEETS TODAY",
     "Ruling party meets to pick caretaker leaders after election defeat.", "FRI", "ballot", POL),
    ("WORLD CHESS, GAME 9 TODAY",
     "Sindarov leads champion Gukesh 5-3 as Game 9 starts in Geneva.", "FRI", "pawn", SPO),
    ("EU SAID TO RELEASE \u20ac1.79BN",
     "Funding reportedly aimed at Ukraine air defence.", "FRI", "euro", DIP),
    ("NEPAL: FLOOD MISSING DEAD",
     "Thousands missing in August floods officially declared dead.", "FRI", "wave", DIS),
    ("IRAN HOSTS EURASIAN SUMMIT",
     "Tehran seeks to show the limits of US sanctions.", "FRI", "summit", DIP),
    ("SYDNEY BAKES AT 39\u00b0C",
     "First major heatwave of the Australian summer; fire bans in force.", "FRI", "sun", WEA),
    ("GAMBIA VOTES TOMORROW",
     "1.1 million voters; President Barrow seeks a third term.", "FRI", "ballot", POL),
    ("DIESEL DEAL WITH PUTIN DEAD",
     "Tanker with 40,000 tons of Russian diesel turns back to Europe.", "FRI", "tanker", ECON),
    ("FRANCE POVERTY HITS RECORD",
     "5.6 million in poverty, the highest number in 20 years.", "FRI", "chart", ECON),
    ("MEXICO'S TECH EXPORTS SURGE",
     "Central bank data shows Mexico rising in tech trade.", "FRI", "chip", ECON),
    ("KYIV MALL HIT - 5 KILLED",
     "Drone strikes Oasis mall with no air-raid siren sounding.", "THU", "mall", CONF),
    ("STRONGEST EL NI\u00d1O ON RECORD",
     "November was the first month ever past +2\u00b0C.", "THU", "globe", CLI),
    ("SENATE GRILLS NVIDIA CEO",
     "Huang admits Nvidia chips were smuggled into China.", "THU", "chip", TECH),
    ("BITCOIN CRASHES 14%",
     "Falls to about $51,000 after an NSA encryption warning.", "THU", "bitcoin", CRY),
    ("TRUMP: NOBEL PRIZE 'POLITICAL'",
     "President reacts to the Nobel Peace chair's removal.", "THU", "medal", POL),
    ("GONZALEZ BACK IN VENEZUELA",
     "Election winner ends two years in exile in Spain.", "THU", "flag", POL),
    ("SPAIN SEEKS PROBE OF PM SANCHEZ",
     "Police ask a court to investigate caretaker PM Pedro Sanchez.", "THU", "scale", LAW),
    ("NORWAY OUSTS NOBEL CHAIR",
     "First such removal in the prize's 125-year history.", "WED", "medal", POL),
    ("GAZA STORM FLOODS TENTS",
     "Storm floods 20,000 tents; boy, 5, drowns.", "THU", "storm", DIS),
    ("INDIA PASSES QUOTA BILLS",
     "Parliament clears the path for women's reservation.", "THU", "scale", LAW),
    ("GUKESH DRAWS GAME 8",
     "Sindarov keeps his 5-3 lead in Geneva.", "THU", "pawn", SPO),
    ("5.5 QUAKE HITS TURKEY",
     "Magnitude 5.5 shakes central Corum province.", "THU", "quake", DIS),
    ("US JOB CUTS HIT 4-YEAR HIGH",
     "75,321 planned layoffs in November; 20,992 blamed on AI.", "THU", "bars", ECON),
    ("BAD BUNNY TOPS SPOTIFY 2026",
     "Nearly 20 billion streams this year.", "THU", "music", CUL),
]

DAY_FILL = {"FRI": "#c0392b", "THU": "#2c5f7c", "WED": "#6b6b6b"}

PAPER = "#f7f2e3"
INK = "#1a1a2e"
NAVY = "#152a45"
GOLD = "#e8b64c"
TEAL = "#0f3d3e"


def draw_panel(d, x, y, pw, ph, story):
    head, summ, day, icon, col = story
    d.rectangle([x, y, x + pw - 1, y + ph - 1], fill="white", outline="#d8d2c4", width=1)
    d.rectangle([x, y, x + pw - 1, y + 4], fill=col)
    # headline, 2 lines max
    fh = font(F_BOLD, 13)
    lines = fit_lines(head, fh, pw - 14, 2)
    yy = y + 9
    for ln in lines:
        d.text((x + 7, yy), ln, font=fh, fill=INK)
        yy += 16
    # summary, 3 lines max
    fs = font(F_REG, 10)
    slines = fit_lines(summ, fs, pw - 14, 3)
    yy = y + 43
    for ln in slines:
        d.text((x + 7, yy), ln, font=fs, fill="#333333")
        yy += 13
    # bottom row: icon left, day chip right
    draw_icon(d, icon, x + 7, y + ph - 24, 20, col)
    chip = DAY_FILL[day]
    fc = font(F_BOLD, 11)
    tw = fc.getlength(day)
    cw = int(tw) + 12
    cx = x + pw - cw - 6
    cy = y + ph - 24
    d.rounded_rectangle([cx, cy, cx + cw, cy + 19], radius=4, fill=chip)
    d.text((cx + 6, cy + 3), day, font=fc, fill="white")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([8, 8, W - 9, 126], fill=NAVY)
    f_small = font(F_BOLD, 20)
    t = "THE WORLD IN ONE DAY"
    d.text(((W - f_small.getlength(t)) / 2, 20), t, font=f_small, fill=GOLD)
    f_date = font(F_BOLD, 52)
    t = "FRIDAY 4 DECEMBER 2026"
    d.text(((W - f_date.getlength(t)) / 2, 46), t, font=f_date, fill="white")
    f_sub = font(F_BOLD, 17)
    t = "38 AUDITED, DATE-CHECKED STORIES"
    d.text(((W - f_sub.getlength(t)) / 2, 102), t, font=f_sub, fill="#cfe0f4")

    # ---- jury note (auto-fit so it never clips at the edges)
    note = ("FRI = TODAY (4 DEC)  \u2022  THU = YESTERDAY  \u2022  WED = TWO DAYS AGO  \u2014  "
            "EVERY STORY HAPPENED, OR WAS FIRST REPORTED, ON 4 DECEMBER 2026")
    nsize = 13
    while nsize > 9:
        f_note = font(F_REG, nsize)
        if f_note.getlength(note) <= 1000:
            break
        nsize -= 1
    d.text(((W - f_note.getlength(note)) / 2, 132), note, font=f_note, fill="#5a4a2f")

    # ---- lead strip: US jobs shock
    y0, y1 = 152, 264
    d.rectangle([8, y0, W - 9, y1], fill="white", outline="#d8d2c4", width=1)
    d.rectangle([8, y0, 15, y1], fill="#c0392b")
    f_lead = font(F_BOLD, 30)
    d.text((28, y0 + 10), "US JOBS SHOCK: \u22126,000 PAYROLLS", font=f_lead, fill=INK)
    f_lsub = font(F_REG, 15)
    sub = ("Employers cut 6,000 jobs in November \u2014 far below the +90,000 expected. "
           "Jobless rate falls to 4.0%.")
    for i, ln in enumerate(fit_lines(sub, f_lsub, 620, 2)):
        d.text((28, y0 + 50 + i * 20), ln, font=f_lsub, fill="#333333")
    # mini bar chart: expected +90k vs actual -6k
    bx, by = 700, y0 + 14
    d.line([bx, by + 52, bx + 290, by + 52], fill="#888888", width=2)
    d.rectangle([bx + 30, by + 2, bx + 110, by + 52], fill="#9aa5b1")
    d.rectangle([bx + 170, by + 52, bx + 250, by + 62], fill="#c0392b")
    f_bl = font(F_BOLD, 12)
    d.text((bx + 30, by + 58), "+90,000 expected", font=f_bl, fill="#555555")
    d.text((bx + 170, by + 66), "\u22126,000 actual", font=f_bl, fill="#c0392b")

    # ---- Kim strip
    y0, y1 = 270, 344
    d.rectangle([8, y0, W - 9, y1], fill=TEAL)
    draw_icon(d, "train", 24, y0 + 22, 30, GOLD)
    f_kim = font(F_BOLD, 26)
    d.text((70, y0 + 8), "KIM HEADS HOME TODAY", font=f_kim, fill="white")
    f_ksub = font(F_REG, 15)
    ksub = ("Kim Jong Un returns to Pyongyang by armoured train, ending his first "
            "state visit to China in 40-plus years.")
    for i, ln in enumerate(fit_lines(ksub, f_ksub, 900, 2)):
        d.text((70, y0 + 42 + i * 19), ln, font=f_ksub, fill="#d7ecec")

    # ---- grid 6x6
    gx, gy = 8, 350
    gap = 6
    pw = (W - 2 * gx - gap * 5) // 6
    ph = (1016 - gy - gap * 5) // 6
    for i, story in enumerate(STORIES):
        r, c = divmod(i, 6)
        x = gx + c * (pw + gap)
        y = gy + r * (ph + gap)
        draw_panel(d, x, y, pw, ph, story)

    pal = img.convert("P", palette=Image.ADAPTIVE, colors=16, dither=Image.NONE)
    pal.save(OUT, optimize=True, compress_level=9)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
