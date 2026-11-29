"""Draw the 29 November 2026 world-news summary image (1024x1024 PNG).

Everything is drawn programmatically with Pillow primitives and the
system DejaVu fonts. Fixed layout, deterministic output.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 27, 48)
PANEL = (22, 42, 68)
INK = (255, 255, 255)
MUT = (168, 188, 214)
ACCENTS = [
    (240, 180, 60),   # Taiwan amber
    (235, 90, 70),    # Spain red
    (80, 200, 160),   # Australia teal
    (200, 120, 220),  # Afghanistan violet
    (240, 120, 50),   # Hormuz orange
    (90, 170, 240),   # LA blue
]

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_center(d, cx, y, s, f, fill):
    d.text((cx, y), s, font=f, fill=fill, anchor="mt")


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=PANEL)
    draw.rounded_rectangle([x, y, x + w, y + 10], radius=5, fill=accent)


def ballot(draw, cx, cy, s, c):
    # box + ballot paper
    draw.rectangle([cx - s, cy - s // 3, cx + s, cy + s], outline=c, width=7)
    draw.rectangle([cx - s // 2, cy - s, cx + s // 2, cy - s // 4], fill=c)
    draw.line([cx - s // 3, cy - s // 2, cx - s // 8, cy - s // 3], fill=BG, width=6)
    draw.line([cx - s // 8, cy - s // 3, cx + s // 3, cy - s * 3 // 4], fill=BG, width=6)


def atom(draw, cx, cy, r, c):
    draw.ellipse([cx - r // 4, cy - r // 4, cx + r // 4, cy + r // 4], fill=c)
    for a in range(3):
        draw.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3], outline=c, width=5)
        # rotate by drawing offset ellipses (cheap pictogram)
        draw.ellipse([cx - r // 3, cy - r, cx + r // 3, cy + r], outline=c, width=5)
        break
    draw.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3], outline=c, width=5)


def school(draw, cx, cy, s, c):
    draw.rectangle([cx - s, cy - s // 4, cx + s, cy + s], outline=c, width=7)
    draw.polygon([(cx - s - 10, cy - s // 4), (cx, cy - s), (cx + s + 10, cy - s // 4)], fill=c)
    draw.rectangle([cx - s // 4, cy + s // 3, cx + s // 4, cy + s], fill=c)
    draw.line([cx, cy - s, cx, cy - s - 22], fill=c, width=6)
    draw.polygon([(cx, cy - s - 22), (cx + 26, cy - s - 14), (cx, cy - s - 6)], fill=c)


def burst(draw, cx, cy, r, c):
    for dx, dy in [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]:
        draw.line([cx + dx * r // 3, cy + dy * r // 3, cx + dx * r, cy + dy * r], fill=c, width=7)


def ship(draw, cx, cy, s, c):
    draw.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 2 // 3, cy + s // 2),
                  (cx - s * 2 // 3, cy + s // 2)], fill=c)
    draw.rectangle([cx - s // 3, cy - s // 2, cx + s // 4, cy], fill=c)
    draw.line([cx - s, cy + s * 3 // 4, cx + s, cy + s * 3 // 4], fill=c, width=6)
    # flame
    draw.polygon([(cx + s // 2, cy - s // 2), (cx + s * 3 // 4, cy - s),
                  (cx + s, cy - s // 2)], fill=(255, 90, 40))


def quake(draw, cx, cy, s, c):
    draw.rectangle([cx - s // 2, cy - s, cx + s // 2, cy + s], outline=c, width=7)
    for i in range(3):
        wy = cy - s + 20 + i * 32
        draw.rectangle([cx - s // 3, wy, cx - 8, wy + 16], fill=c)
        draw.rectangle([cx + 8, wy, cx + s // 3, wy + 16], fill=c)
    draw.line([cx - s, cy + s + 14, cx - s // 3, cy + s + 6, cx, cy + s + 16,
               cx + s // 3, cy + s + 6, cx + s, cy + s + 14], fill=c, width=7)


def kangaroo_arrow(draw, cx, cy, s, c):
    # ballot box + rising arrow (change of power)
    ballot(draw, cx - s // 3, cy, s * 2 // 3, c)
    draw.line([cx + s // 6, cy + s // 2, cx + s, cy - s // 2], fill=c, width=10)
    draw.polygon([(cx + s, cy - s // 2), (cx + s - 34, cy - s // 2), (cx + s, cy - s // 2 + 34)], fill=c)


def sun(draw, cx, cy, r, c):
    draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=c)
    for dx, dy in [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]:
        draw.line([cx + dx * r * 3 // 4, cy + dy * r * 3 // 4, cx + dx * r, cy + dy * r], fill=c, width=7)


STORIES = [
    ("TAIWAN", "KMT 11 · DPP 10", "Nuclear vote PASSES", "ballot"),
    ("SPAIN VOTES", "Sanchez vs Feijoo", "Voting today · far right eyes power", "sun"),
    ("AUSTRALIA", "Labor crushed", "Conservatives win Victoria", "arrow"),
    ("AFGHANISTAN", "Blast by school", "10 killed · 110 hurt", "school"),
    ("HORMUZ", "Tankers hit mines", "2 on fire, Iran says", "ship"),
    ("LOS ANGELES", "M5.0 quake", "Aftershocks · no major damage", "quake"),
]

ICONS = {"ballot": ballot, "sun": sun, "arrow": kangaroo_arrow,
         "school": school, "ship": ship, "quake": quake}


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    text_center(d, W // 2, 14, "SUNDAY 29 NOVEMBER 2026", font(BOLD, 52), INK)
    text_center(d, W // 2, 74, "THE WORLD IN ONE DAY", font(REG, 26), MUT)
    d.line([40, 112, W - 40, 112], fill=(60, 90, 130), width=3)

    # Panels: 2 cols x 3 rows
    px, py, pw, ph, gap = 24, 128, 476, 252, 16
    for i, (title, l1, l2, icon) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = px + col * (pw + gap)
        y = py + row * (ph + gap)
        ac = ACCENTS[i]
        panel(d, x, y, pw, ph, ac)
        cx = x + 92
        cy = y + 118
        if icon == "school":
            ICONS[icon](d, cx - 8, cy, 48, ac)
            burst(d, cx + 44, cy - 62, 22, (255, 120, 80))
        elif icon == "ballot":
            ICONS[icon](d, cx - 22, cy, 48, ac)
            atom(d, cx + 46, cy - 50, 26, ac)
        else:
            ICONS[icon](d, cx, cy, 54, ac)
        tx = x + 186
        d.text((tx, y + 24), title, font=font(BOLD, 28), fill=INK)
        d.text((tx, y + 66), l1, font=font(BOLD, 26), fill=ac)
        for j, ln in enumerate(wrap(d, l2, font(REG, 26), pw - 196)):
            d.text((tx, y + 110 + j * 34), ln, font=font(REG, 26), fill=MUT)

    # Also-today strip
    sy = 920
    d.rounded_rectangle([24, sy, W - 24, H - 14], radius=14, fill=(30, 58, 92))
    text_center(d, W // 2, sy + 8, "ALSO TODAY", font(BOLD, 23), (255, 210, 110))
    text_center(d, W // 2, sy + 38,
                "Israel unity talks · Saudi downs Houthi missile", font(REG, 24), INK)
    text_center(d, W // 2, sy + 66,
                "Spain into Davis Cup final · Macy's parade held", font(REG, 24), INK)

    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
