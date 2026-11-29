"""Composes the Tomte Town character lineup from the team's sprites.

Two Tomtes (villager + Commander) on the left, the three living-trash enemies on the
right, on the site's ink-and-grid background. Output: Images/TomteTown/cast.png
(then run tools/media.py to make the web versions).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SPR = Path("D:/Projects/Gamedev/Game Jams/Procrastinators/Procrastinators/Assets/_Game/Art/Sprites")
OUT = ROOT / "Images" / "TomteTown" / "cast.png"

W, H = 2400, 1350
INK, INK2, LINE, MUTED = (10, 12, 16), (17, 20, 25), (255, 255, 255, 12), (134, 139, 150)
GROUND = 1255


def trim(im):
    return im.crop(im.getchannel("A").getbbox())


def split_columns(im):
    """Split a sprite sheet into the pieces separated by fully transparent columns."""
    a = im.getchannel("A")
    cols = [any(a.getpixel((x, y)) > 8 for y in range(0, im.height, 4)) for x in range(im.width)]
    parts, start = [], None
    for x, filled in enumerate(cols + [False]):
        if filled and start is None:
            start = x
        elif not filled and start is not None:
            if x - start > 20:
                parts.append(trim(im.crop((start, 0, x, im.height))))
            start = None
    return parts


def fit_h(im, h):
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


canvas = Image.new("RGBA", (W, H), INK2 + (255,))
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = ImageDraw.Draw(grid)
for x in range(0, W, 75):
    g.line([(x, 0), (x, H)], fill=LINE, width=2)
for y in range(0, H, 75):
    g.line([(0, y), (W, y)], fill=LINE, width=2)
canvas = Image.alpha_composite(canvas, grid)
d = ImageDraw.Draw(canvas)
d.rectangle([0, GROUND, W, H], fill=INK + (255,))
d.line([(0, GROUND), (W, GROUND)], fill=(61, 66, 77), width=3)

villager, commander = split_columns(Image.open(SPR / "Front.png").convert("RGBA"))
bag = trim(Image.open(SPR / "Enemies/Enemy_TrashBag_Front.png").convert("RGBA"))
brute = trim(Image.open(SPR / "Enemies/Enemy_CanBrute_Front.png").convert("RGBA"))
apple = trim(Image.open(SPR / "Enemies/Enemy_Apple_Front.png").convert("RGBA"))

# Heights follow the game: the Commander and the Can Brute are the big ones,
# Rotten Apples come in swarms and are small. Each group is spread evenly
# across its half of the image, so nothing overlaps.
DIVIDER = 960
groups = [
    ((90, DIVIDER - 50), [(villager, 530), (commander, 820)]),
    ((DIVIDER + 70, W - 90), [(bag, 570), (brute, 770), (apple, 470)]),
]
cast = []
for (x0, x1), members in groups:
    sized = [fit_h(s, h) for s, h in members]
    gap = (x1 - x0 - sum(s.width for s in sized)) / (len(sized) + 1)
    x = x0 + gap
    for s in sized:
        cast.append((s, x + s.width / 2))
        x += s.width + gap

for s, cx in cast:
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([cx - s.width * 0.42, GROUND - 18, cx + s.width * 0.42, GROUND + 22], fill=(0, 0, 0, 110))
    canvas = Image.alpha_composite(canvas, shadow)
    canvas.alpha_composite(s, (round(cx - s.width / 2), GROUND - s.height + 8))

d = ImageDraw.Draw(canvas)
font = ImageFont.truetype(str(ROOT / "fonts" / "BebasNeue-Regular.ttf"), 54)
d.text((90, 70), "TOMTES", font=font, fill=(0, 229, 160))
d.text((1080, 70), "LIVING TRASH", font=font, fill=MUTED)
d.line([(DIVIDER, 70), (DIVIDER, GROUND - 40)], fill=(61, 66, 77), width=3)

OUT.parent.mkdir(parents=True, exist_ok=True)
canvas.convert("RGB").save(OUT, optimize=True)
print("saved", OUT)
