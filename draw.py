#!/usr/bin/env python3
"""Draw the news-image-20261127 front page: THE WORLD TODAY, Friday 27 Nov 2026.
Written by hand in this session. Renders with PIL + system DejaVu fonts.
Output: entry.png, 1024x1024, <= 1 MiB. No network, no wall-clock, no random.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (15, 15, 15)
PAPER = (250, 247, 238)
RED = (178, 34, 28)
BLUE = (28, 62, 120)
GREY = (90, 88, 82)
LIGHT = (232, 228, 218)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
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


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# (kicker, headline, deck) -- every story verified from 27 Nov 2026 reporting.
LEADS = [
    ("KUWAIT  |  MIDDLE EAST",
     "Iranian drone strike kills two Italians in Kuwait",
     "Kuwait says an Iranian drone killed two Italian workers; Tehran denies responsibility. The strike raises fears of a wider Gulf confrontation."),
    ("UNITED STATES  |  THANKSGIVING",
     "Storm halts America on Thanksgiving",
     "New York postpones the 100th Macy's parade for the first time; 800,000 homes lose power; 1,000 flights delayed."),
    ("GAZA  |  MIDDLE EAST",
     "Hamas weighs reply as Israel kills 10 in Gaza",
     "Hospital officials say ten were killed in Israeli strikes; the toll since the October 2025 ceasefire reaches 1,705."),
]

PANELS = [
    ("UNITED KINGDOM", "UK net migration falls to lowest since 1997", "Excluding the pandemic, arrivals drop to a 29-year low."),
    ("EUROPE", "Trump tells Putin to pull back in Europe", "Trump and the NATO chief urge Russia not to widen the Ukraine war."),
    ("TRADE", "Trump confirms new tariffs on EU and China", "US plans fresh duties on the EU, China and other partners."),
    ("ECONOMY", "Trump demands probe into 'fake' GDP figures", "Growth revised up to 4.3%; the president alleges error."),
    ("FRANCE", "Depardieu to stand trial for alleged rape", "Paris court rules the actor must face trial over a 2018 allegation."),
    ("SPAIN", "Tanker capsizes off Ibiza, one dead", "Diesel tanker carrying up to 7,000 tonnes sinks."),
    ("THAILAND", "Nine hurt in Bangkok refinery blast", "Three critically injured after an explosion at an oil facility."),
    ("CONGO", "Ebola cases pass 12,000 in Congo", "Unrest forces responders to pull out of outbreak zones."),
    ("NEPAL", "Nepal declares 4,000 landslide missing dead", "Government begins formal declaration for the victims."),
    ("NORTH KOREA", "Kim vows permanent nuclear armament", "Pyongyang accuses the US of raising threats."),
    ("CHINA", "China sentences official to death for spying", "Government official convicted of spying for a foreign power."),
    ("GERMANY", "Bomb threats hit schools in Germany, Denmark", "Schools receive threats by email; police respond."),
    ("WORLD", "47,000 women killed by relatives in 2025", "About five an hour, a UN report finds."),
    ("VATICAN", "Pope Francis diaries reveal visions of the devil", "Private diaries show a two-year spiritual crisis."),
    ("LIBYA", "Zelenskyy: Ukraine hit Russian warship in Libya", "Libya suspects a drone attack on a Russian ship at Benghazi."),
    ("PACIFIC", "Solomon Islands may swap China pact for Australia", "Honiara reportedly plans a new security treaty."),
    ("IRAN", "Singer gets 74 lashes for performing unveiled", "Parastoo Ahmadi sentenced for singing without hijab."),
    ("INDIA", "India's top court curbs PMLA attachments", "A judicial member must sit on the bench to confirm a seizure."),
    ("SPACE", "SpaceX cleared to launch a million satellites", "Approval for an orbital data-centre constellation."),
    ("CHESS", "Gukesh and Sindarov still level at 1.5-1.5", "Marathon Game 3 draw in Geneva after nearly five hours."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---- top rule + dateline ----
    d.rectangle([M, 16, W - M, 20], fill=INK)
    d.text((M, 26), "EST. 2026  |  ONE DAY, ONE PAGE", font=font(SANSB, 13), fill=GREY)
    d.text((W - M - d.textlength("PRICE: THE WORLD'S NEWS", font=font(SANSB, 13)), 26),
           "PRICE: THE WORLD'S NEWS", font=font(SANSB, 13), fill=GREY)

    # ---- masthead (fit to page width) ----
    title = "THE WORLD TODAY"
    size = 96
    while size > 40:
        tf = font(SERIFB, size)
        if d.textlength(title, font=tf) <= W - 2 * M:
            break
        size -= 2
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 44), title, font=tf, fill=INK)
    d.rectangle([M, 158, W - M, 162], fill=INK)
    date_line = "FRIDAY, 27 NOVEMBER 2026"
    df = font(SERIFB, 34)
    dw = d.textlength(date_line, font=df)
    d.text(((W - dw) / 2, 170), date_line, font=df, fill=RED)
    sub = "THE WORLD'S NEWS OF FRIDAY 27 NOVEMBER 2026  --  EVERY STORY BELOW HAPPENED OR WAS FIRST REPORTED THAT DAY"
    sf = font(SANSB, 13)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 214), sub, font=sf, fill=INK)
    d.rectangle([M, 238, W - M, 242], fill=INK)

    # ---- lead 1: full width ----
    y = 254
    kick, head, deck = LEADS[0]
    d.text((M, y), kick, font=font(SANSB, 14), fill=RED)
    y += 22
    hf = font(SERIFB, 40)
    y = draw_lines(d, wrap(d, head, hf, W - 2 * M), M, y, hf, INK, 46)
    y += 4
    df2 = font(SANS, 17)
    y = draw_lines(d, wrap(d, deck, df2, W - 2 * M), M, y, df2, INK, 23)
    y += 8
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 10

    # ---- leads 2 and 3: two columns ----
    col_w = (W - 2 * M - 24) // 2
    top_y = y
    max_y = top_y
    for i, (kick, head, deck) in enumerate(LEADS[1:]):
        x = M + i * (col_w + 24)
        yy = top_y
        d.text((x, yy), kick, font=font(SANSB, 13), fill=RED)
        yy += 20
        hf = font(SERIFB, 27)
        yy = draw_lines(d, wrap(d, head, hf, col_w), x, yy, hf, INK, 32)
        yy += 3
        df2 = font(SANS, 15)
        yy = draw_lines(d, wrap(d, deck, df2, col_w), x, yy, df2, INK, 20)
        max_y = max(max_y, yy)
    y = max_y + 8
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 10

    # ---- story grid: 4 columns ----
    cols = 4
    gap = 14
    cw = (W - 2 * M - (cols - 1) * gap) // cols
    rows = (len(PANELS) + cols - 1) // cols
    grid_top = y
    grid_bottom = H - 44
    rh = (grid_bottom - grid_top) // rows
    kf = font(SANSB, 11)
    hf = font(SERIFB, 15)
    df2 = font(SANS, 11)
    for idx, (kick, head, deck) in enumerate(PANELS):
        r, c = divmod(idx, cols)
        x = M + c * (cw + gap)
        yy = grid_top + r * rh + 4
        d.text((x, yy), kick, font=kf, fill=RED)
        yy += 13
        yy = draw_lines(d, wrap(d, head, hf, cw)[:2], x, yy, hf, INK, 17)
        yy = draw_lines(d, wrap(d, deck, df2, cw)[:2], x, yy + 1, df2, GREY, 14)
        if c < cols - 1:
            d.line([x + cw + gap // 2, grid_top + r * rh + 4,
                    x + cw + gap // 2, grid_top + (r + 1) * rh - 4], fill=LIGHT, width=1)
        if r < rows - 1:
            d.line([x, grid_top + (r + 1) * rh - 2, x + cw,
                    grid_top + (r + 1) * rh - 2], fill=LIGHT, width=1)

    # ---- footer ----
    fy = H - 36
    d.rectangle([M, fy - 6, W - M, fy - 4], fill=INK)
    foot = "SOURCES: BBC, REUTERS, THE NEW YORK TIMES, THE HINDU, INDIA TODAY  |  ALL EVENTS OF FRIDAY 27 NOVEMBER 2026"
    ff = font(SANSB, 11)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, fy + 2), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
