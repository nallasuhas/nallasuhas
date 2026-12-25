"""Render Conway's Game of Life, seeded with a name, as light and dark GIFs.

Usage: pip install pillow && python scripts/game_of_life.py [NAME]
Letters available: those in FONT below (add more as 5x7 bitmaps).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

COLS, ROWS, CELL, GAP = 100, 30, 8, 1
SCALE = 2             # each font pixel becomes SCALE x SCALE cells
GENERATIONS = 160
HOLD_MS, FRAME_MS = 1500, 100

FONT = {
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
}

# Background, empty cell, then live cells from newborn to oldest.
THEMES = {
    "dark": ("#0d1117", "#161b22", "#39d353", "#26a641", "#006d32", "#0e4429"),
    "light": ("#ffffff", "#ebedf0", "#216e39", "#30a14e", "#40c463", "#9be9a8"),
}


def seed(name):
    """Return {(x, y): age} with the name centred on the grid."""
    width = (len(name) * 6 - 1) * SCALE
    left, top = (COLS - width) // 2, (ROWS - 7 * SCALE) // 2
    if left < 0:
        sys.exit("Name is too long for the grid; increase COLS.")
    return {
        (left + (i * 6 + x) * SCALE + dx, top + y * SCALE + dy): 0
        for i, letter in enumerate(name)
        for y, row in enumerate(FONT[letter])
        for x, bit in enumerate(row) if bit == "1"
        for dx in range(SCALE) for dy in range(SCALE)
    }


def step(cells):
    """Advance one generation (B3/S23) on a grid whose edges wrap around."""
    counts = {}
    for x, y in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    key = ((x + dx) % COLS, (y + dy) % ROWS)
                    counts[key] = counts.get(key, 0) + 1
    return {
        c: cells[c] + 1 if c in cells else 0
        for c, n in counts.items() if n == 3 or (n == 2 and c in cells)
    }


def draw(cells, palette):
    img = Image.new("P", (COLS * CELL + GAP, ROWS * CELL + GAP), 0)
    img.putpalette([int(c[i:i + 2], 16) for c in palette for i in (1, 3, 5)])
    pen = ImageDraw.Draw(img)
    for x in range(COLS):
        for y in range(ROWS):
            age = cells.get((x, y))
            colour = 1 if age is None else 2 + min(age // 2, 3)
            px, py = x * CELL + GAP, y * CELL + GAP
            pen.rectangle((px, py, px + CELL - GAP - 1, py + CELL - GAP - 1), fill=colour)
    return img


def main():
    name = (sys.argv[1] if len(sys.argv) > 1 else "SUHAS").upper()
    history = [seed(name)]
    for _ in range(GENERATIONS):
        history.append(step(history[-1]))
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme, palette in THEMES.items():
        frames = [draw(cells, palette) for cells in history]
        frames[0].save(
            out / f"game-of-life-{theme}.gif", save_all=True, append_images=frames[1:],
            duration=[HOLD_MS] + [FRAME_MS] * GENERATIONS, loop=0,
        )
    print("Live cells every 20 generations:", [len(h) for h in history[::20]])


if __name__ == "__main__":
    main()
