"""Builds the single image used by the font: a 4x4 grid of 256x256 cells.

All glyphs share one provider (ascent 13 = top of the chest GUI), so each drawing is placed
at its own height inside its cell. The order must match "chars" in assets/minecraft/font/default.json.
"""
import sys
from PIL import Image

def load(name):
    return Image.open(f"BigMenus/{name}.png").convert("RGBA")

def cell():
    return Image.new("RGBA", (256, 256))

# \uF801: BigMenus menu
menu = cell()
menu.paste(load("bigmenus_54_gui").crop((0, 0, 176, 222)), (0, 0))
cells = [menu]

# \uF831-\uF836: chest of 1 to 6 rows, cut the same way vanilla does
chest = load("bigmenus_generic_54_gui")
for rows in range(1, 7):
    top = rows * 18 + 17
    img = cell()
    img.paste(chest.crop((0, 0, 176, top)), (0, 0))
    img.paste(chest.crop((0, 126, 176, 222)), (0, top))
    cells.append(img)

# \uF841-\uF846: 18x18 slot cover, one per row
nop = load("bigmenus_nop")
for row in range(6):
    img = cell()
    img.paste(nop, (0, 17 + 18 * row))
    cells.append(img)

atlas = Image.new("RGBA", (1024, 1024))
for i, img in enumerate(cells):
    atlas.paste(img, (i % 4 * 256, i // 4 * 256))
atlas.save(sys.argv[1])
