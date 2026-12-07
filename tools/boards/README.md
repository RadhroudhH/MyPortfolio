# Petit Conducteur boards (English)

The original design boards are in French (`Images/Petit Conducteur/*.png`). These files rebuild them in English:

1. `python tools/boards/make_parts.py`: cuts the real game captures and icons out of the French boards into `parts/`, and repaints the map labels (ÉCOLE to SCHOOL, D to S for start, A to F for finish).
2. Edit the text in `boards.html` if needed.
3. Render each `.board` section to a PNG in `Images/Petit Conducteur/en/` at 1× scale. Serve the folder above the repo (`python -m http.server 8765`), open `http://127.0.0.1:8765/MyPortfolio/tools/boards/boards.html` and screenshot the elements `#dangers`, `#hero`, `#menus` and `#level` (any browser screenshot tool, or Playwright's element screenshot).
4. `python tools/media.py --force` and `python tools/build.py`.
