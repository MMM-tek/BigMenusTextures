import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw

def load(name):
    return Image.open(f"BigMenus/{name}.png").convert("RGBA")

def cell():
    return Image.new("RGBA", (256, 256))

# One bad provider makes Minecraft drop the whole font (every menu shows white boxes), so stop here.
for provider in json.load(open("assets/minecraft/font/default.json"))["providers"]:
    if provider["type"] == "bitmap" and provider["ascent"] > provider.get("height", 8):
        raise ValueError(f"ascent {provider['ascent']} is higher than the height in {provider['file']}")

output = Path(sys.argv[1])
output.parent.mkdir(parents=True, exist_ok=True)

# Main menu backgrounds + slot covers (nop)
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

# \uF850-\uF885: toast pieces 1-9, each one in the six rows. All share the menu atlas and its
# ascent, so the row is set by where the piece is painted inside its cell.
# The nop goes underneath so the slot square does not show through the rounded corners.
for tile in range(1, 10):
    toast = load(f"toast_{tile}")
    if toast.size != (18, 18):
        raise ValueError(f"toast_{tile}.png debe medir 18x18")
    piece = nop.copy()
    piece.alpha_composite(toast)
    for row in range(6):
        img = cell()
        img.paste(piece, (0, 17 + 18 * row))
        cells.append(img)

# \uF803-\uF806: 3 to 6 rows with the title plate of bigmenus_54_gui and no slot squares ("panel_<rows>")
for rows in range(3, 7):
    top = rows * 18 + 17
    img = cell()
    img.paste(menu.crop((0, 0, 176, top)), (0, 0))
    img.paste(menu.crop((0, 126, 176, 222)), (0, top))
    ImageDraw.Draw(img).rectangle((3, 17, 172, top - 1), fill=img.getpixel((4, 12)))
    cells.append(img)

# \uF807-\uF80B: bigmenus_54_gui in the other sizes (background "bigmenus_<slots>")
for slots in range(9, 54, 9):
    img = cell()
    img.paste(load(f"bigmenus_{slots}_gui").crop((0, 0, 176, slots * 2 + 113)), (0, 0))
    cells.append(img)

atlas = Image.new("RGBA", (8 * 256, 10 * 256))
for i, img in enumerate(cells):
    atlas.paste(img, (i % 8 * 256, i // 8 * 256))
atlas.save(output)

print("Generated font atlases")
