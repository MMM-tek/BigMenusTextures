
import sys
from PIL import Image

def load(name):
    return Image.open(f"BigMenus/{name}.png").convert("RGBA")

def cell():
    return Image.new("RGBA", (256, 256))

menu = cell()
menu.paste(load("bigmenus_54_gui").crop((0, 0, 176, 222)), (0, 0))
cells = [menu]

chest = load("bigmenus_generic_54_gui")
for rows in range(1, 7):
    top = rows * 18 + 17
    img = cell()
    img.paste(chest.crop((0, 0, 176, top)), (0, 0))
    img.paste(chest.crop((0, 126, 176, 222)), (0, top))
    cells.append(img)

nop = load("bigmenus_nop")
for row in range(6):
    img = cell()
    img.paste(nop, (0, 17 + 18 * row))
    cells.append(img)

for i in range(1, 10):
    img = cell()
    toast = load(f"toast_{i}")
    img.paste(toast, (0, 0))
    cells.append(img)

atlas = Image.new("RGBA", (1024, 1024))
for i, img in enumerate(cells):
    atlas.paste(img, (i % 4 * 256, i // 4 * 256))

atlas.save(sys.argv[1])
