"""Builds the optimized images and videos the site uses.

Sources stay where they are (Images/ in this repo, plus the original project
folders on D:). Outputs go to assets/media/<project>/ and a manifest with every
file's pixel size is written to tools/media.json, which build.py reads so each
<img> gets width/height attributes (no layout shift).

Run:  python tools/media.py          (needs Pillow and ffmpeg on PATH)
Re-running is safe: existing outputs are skipped unless --force is given.
"""

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "media"
MANIFEST = ROOT / "tools" / "media.json"
FORCE = "--force" in sys.argv

IMG = ROOT / "Images"
D = Path("D:/Projects")
GAMEDEV = D / "Gamedev"

# (project, output name, source, widths). Widths larger than the source are skipped.
IMAGES = [
    ("brand", "mrr-icon", IMG / "MRR Icon.png", [32, 180, 512]),
    ("neon-ghost-protocol", "shot-1", IMG / "NGP/neon-shot-1.png", [524]),
    ("neon-ghost-protocol", "shot-2", IMG / "NGP/neon-shot-2.png", [527]),
    ("neon-ghost-protocol", "shot-3", IMG / "NGP/neon-shot-3.png", [516]),
    ("neon-ghost-protocol", "shot-4", IMG / "NGP/neon-shot-4.png", [523]),
    ("neon-ghost-protocol", "shot-5", IMG / "NGP/neon-shot-5.png", [527]),
    ("neon-ghost-protocol", "main-menu", GAMEDEV / "Marketing/Neon Ghost Protocol/Screenshots/MainMenu.png", [542]),
    ("neon-ghost-protocol", "capsule", IMG / "NGP/Neon Ghost Protocol Small.png", [630]),
    ("counts-down", "cover", IMG / "Counts Down/Counts Down.png", [640, 1280]),
    ("counts-down", "shot-1", IMG / "Counts Down/counts-down-1.png", [800, 1600]),
    ("counts-down", "shot-2", IMG / "Counts Down/counts-down-2.png", [800, 1600]),
    ("counts-down", "shot-3", IMG / "Counts Down/counts-down-3.png", [800, 1600]),
    ("counts-down", "shot-4", IMG / "Counts Down/counts-down-4.png", [800, 1600]),
    ("bubble-trouble", "cover", IMG / "BubbleTrouble/BubbleTrouble.png", [640, 1280]),
    ("wear", "cover", IMG / "BubbleTrouble/Wear.png", [480, 929]),
    ("tomte-town", "intro-1", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_1.png", [800, 1600]),
    ("tomte-town", "intro-2", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_2.png", [800, 1600]),
    ("tomte-town", "intro-3", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_3.png", [800, 1600]),
    ("tomte-town", "intro-4", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_4.png", [800, 1600]),
    ("tomte-town", "intro-5", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_5.png", [800, 1600]),
    ("tomte-town", "intro-6", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_6.png", [800, 1600]),
    ("tomte-town", "intro-7", GAMEDEV / "Game Jams/Procrastinators/Assets Used/slide_7.png", [800, 1600]),
    ("tomte-town", "resources", GAMEDEV / "Game Jams/Procrastinators/Assets Used/Des matières brutes aux ressources.png", [800, 1536]),
    ("tomte-town", "cast", IMG / "TomteTown/cast.png", [800, 1600]),  # built by tools/tomte_cast.py
    ("tomte-town", "can-brute", GAMEDEV / "Game Jams/Procrastinators/Assets Used/CanBruteFrontNew.jpeg", [600, 1200]),
    ("petit-conducteur", "car", IMG / "Petit Conducteur/car.png", [800, 1155]),
    ("petit-conducteur", "debug-graphs", D / "School/FAC/Actual 9raya/Ajlani/Ajlani/ONSR-Jeu-Routiere/docs/charts/graphe_en_jeu.png", [800, 1600]),
    ("petit-conducteur", "traffic-light", D / "School/FAC/Actual 9raya/Ajlani/Ajlani/ONSR-Jeu-Routiere/docs/charts/feux_lisibles.png", [800, 1600]),
    ("petit-conducteur", "level-plan", IMG / "Petit Conducteur/en/plan_niveau_en.png", [1000, 2000]),
    ("petit-conducteur", "board-dangers", IMG / "Petit Conducteur/en/planche_dangers_en.png", [1000, 2000]),
    ("petit-conducteur", "board-hero", IMG / "Petit Conducteur/en/planche_heros_en.png", [1000, 2000]),
    ("petit-conducteur", "board-menus", IMG / "Petit Conducteur/en/planche_menu_en.png", [1000, 2000]),
    ("renomals", "shot-1", GAMEDEV / "Marketing/Renomals/Screenshots/Capture d'écran 2026-05-17 220235.png", [640, 1280]),
    ("renomals", "shot-2", GAMEDEV / "Marketing/Renomals/Screenshots/Capture d'écran 2026-05-17 220103.png", [640, 1056]),
]

# Silent looping clips: (project, name, source, start s, duration s, ffmpeg scale, crf)
VIDEOS = [
    ("neon-ghost-protocol", "loop-wide", IMG / "NGP/ngp_playthrough_1000x750.gif", 0, 7.5, "1000:750", 27),
    ("neon-ghost-protocol", "loop-portrait", D / "Video/montage/NGP/NPG GAMEPLAY SHORT.mp4", 18, 14, "540:960", 29),
    ("petit-conducteur", "loop", D / "School/FAC/Actual 9raya/Ajlani/Ajlani/ONSR-Jeu-Routiere/docs/Presentation/Gameplay_45s.mp4", 3, 24, "960:466", 28),
    ("bubble-trouble", "loop", GAMEDEV / "Game Jams/GGJ Bubble Trouble/useful/Bubble Trouble.mov", 4, 18, "1280:720", 30),
]

# Sources with baked-in letterbox bars: crop to the picture (16:9 from the centre).
CROP = {"Bubble Trouble.mov": "crop=3300:1856:270:152,", "Gameplay_45s.mp4": "crop=1280:620:0:50,"}

# Stills pulled from videos: (project, name, source, time s, width)
STILLS = [
    ("bubble-trouble", "still-1", GAMEDEV / "Game Jams/GGJ Bubble Trouble/useful/Bubble Trouble.mov", 9, 1280),
    ("bubble-trouble", "still-2", GAMEDEV / "Game Jams/GGJ Bubble Trouble/useful/Bubble Trouble.mov", 17, 1280),
    ("bubble-trouble", "still-3", GAMEDEV / "Game Jams/GGJ Bubble Trouble/useful/Bubble Trouble.mov", 29, 1280),
    ("bubble-trouble", "still-4", GAMEDEV / "Game Jams/GGJ Bubble Trouble/useful/Bubble Trouble.mov", 45, 1280),
]

manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() and not FORCE else {}


def record(path, w, h):
    manifest[path.relative_to(ROOT).as_posix()] = [w, h]


def save_webp(im, dest, q=78):
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=q, method=6)
    record(dest, *im.size)


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


for project, name, src, widths in IMAGES:
    im = Image.open(src)
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    for w in widths:
        w = min(w, im.width)
        dest = OUT / project / f"{name}-{w}.webp"
        if dest.exists() and not FORCE:
            continue
        h = round(im.height * w / im.width)
        save_webp(im.resize((w, h), Image.LANCZOS), dest)
        if project == "brand":
            png = dest.with_suffix(".png")
            im.resize((w, h), Image.LANCZOS).save(png, optimize=True)
            record(png, w, h)

for project, name, src, start, dur, scale, crf in VIDEOS:
    mp4 = OUT / project / f"{name}.mp4"
    poster = OUT / project / f"{name}-poster.webp"
    mp4.parent.mkdir(parents=True, exist_ok=True)
    if not mp4.exists() or FORCE:
        ffmpeg("-ss", start, "-t", dur, "-i", src, "-an",
               "-vf", f"{CROP.get(src.name, '')}scale={scale}:flags=lanczos,fps=30,format=yuv420p",
               "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-profile:v", "high",
               "-movflags", "+faststart", mp4)
    if not poster.exists() or FORCE:
        tmp = poster.with_suffix(".png")
        ffmpeg("-ss", "0.5", "-i", mp4, "-frames:v", "1", tmp)
        save_webp(Image.open(tmp).convert("RGB"), poster, 72)
        tmp.unlink()
    w, h = map(int, scale.split(":"))
    record(mp4, w, h)

for project, name, src, t, width in STILLS:
    dest = OUT / project / f"{name}-{width}.webp"
    if dest.exists() and not FORCE:
        continue
    tmp = dest.with_suffix(".png")
    tmp.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg("-ss", t, "-i", src, "-frames:v", "1", "-vf", f"{CROP.get(src.name, '')}scale={width}:-2:flags=lanczos", tmp)
    im = Image.open(tmp).convert("RGB")
    save_webp(im, dest)
    small = dest.with_name(f"{name}-{width // 2}.webp")
    save_webp(im.resize((width // 2, round(im.height / 2)), Image.LANCZOS), small)
    tmp.unlink()

MANIFEST.write_text(json.dumps(dict(sorted(manifest.items())), indent=1))
total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
print(f"{len(manifest)} files, {total / 1e6:.1f} MB in assets/media")
