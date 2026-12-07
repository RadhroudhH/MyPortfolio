"""Cuts the real game captures and icons out of the original French boards (Images/Petit Conducteur/*.png)
so the English boards in this folder can reuse them. Also repaints the three French labels baked
into the level map: ÉCOLE -> SCHOOL, D (départ) -> S (start), A (arrivée) -> F (finish).

Run:  python tools/boards/make_parts.py   then render the *.html boards (see README in this folder).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Images" / "Petit Conducteur"
OUT = Path(__file__).resolve().parent / "parts"
OUT.mkdir(exist_ok=True)
BOLD = "C:/Windows/Fonts/segoeuib.ttf"


def crop(name, file, box):
    Image.open(SRC / file).convert("RGB").crop(box).save(OUT / f"{name}.png", optimize=True)


# Dangers board: 3 x 2 captures (inset a few px to stay clear of the rounded card corners)
cols = [(47, 660), (694, 1306), (1340, 1953)]
rows = [(169, 556), (726, 1113)]
names = ["traffic-light", "stop", "parked-cars", "crossing", "ambulance", "school"]
for i, name in enumerate(names):
    (x0, x1), (y0, y1) = cols[i % 3], rows[i // 3]
    crop(f"danger-{name}", "planche_dangers.png", (x0 + 2, y0 + 2, x1 - 2, y1))

# Hero board: the big capture, the two seatbelt icons and the four controls
crop("hero-car", "planche_heros.png", (48, 170, 1225, 1051))
crop("belt-off", "planche_heros.png", (1322, 248, 1478, 410))
crop("belt-on", "planche_heros.png", (1726, 248, 1882, 410))
for name, cx in [("go", 1351), ("brake", 1524), ("reverse", 1696), ("horn", 1868)]:
    crop(f"ctrl-{name}", "planche_heros.png", (cx - 54, 610, cx + 54, 718))

# Menus board: the two in-game captures (the numbered markers are part of them)
crop("menu-home", "planche_menu.png", (41, 150, 979, 677))
crop("menu-settings", "planche_menu.png", (1021, 150, 1959, 677))

# Level map, with its French labels repainted (drawn at 4x, then scaled down, for smooth edges)
mp = Image.open(SRC / "plan_niveau.png").convert("RGB").crop((41, 41, 1639, 1639))
GREEN = (60, 203, 127)
NAVY = (27, 42, 73)


def repaint(img, box, draw_fn, scale=4):
    x0, y0, x1, y1 = box
    patch = img.crop(box).resize(((x1 - x0) * scale, (y1 - y0) * scale), Image.LANCZOS)
    draw_fn(ImageDraw.Draw(patch), scale)
    img.paste(patch.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))


def letter_disc(cx, cy, r, letter, size):
    # cx, cy in map coordinates (the map crop starts at 41, 41 in the original board)
    cx, cy = cx - 41, cy - 41
    box = (int(cx - r - 2), int(cy - r - 2), int(cx + r + 3), int(cy + r + 3))

    def draw(d, s):
        ox, oy = (cx - box[0]) * s, (cy - box[1]) * s
        d.ellipse([ox - r * s, oy - r * s, ox + r * s, oy + r * s], fill=GREEN)
        f = ImageFont.truetype(BOLD, size * s)
        d.text((ox, oy + s), letter, font=f, fill="white", anchor="mm")

    repaint(mp, box, draw)


letter_disc(469, 1549, 26.5, "S", 30)  # start
letter_disc(1190.6, 490.6, 21.5, "F", 26)  # finish (inside the green ring)


def school_label(d, s):
    w, h = (1008 - 908) * s, (1250 - 1210) * s
    d.rounded_rectangle([0, 0, w, h], radius=4 * s, fill="white")
    f = ImageFont.truetype(BOLD, 25 * s)
    d.text((w / 2, h / 2), "SCHOOL", font=f, fill=NAVY, anchor="mm")


repaint(mp, (908 - 41, 1210 - 41, 1008 - 41, 1250 - 41), school_label)
mp.save(OUT / "level-map.png", optimize=True)
print("parts written to", OUT)
