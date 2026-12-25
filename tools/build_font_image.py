import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def load(name):
    return Image.open(f"BigMenus/{name}.png").convert("RGBA")

def cell():
    return Image.new("RGBA", (256, 256))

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

atlas = Image.new("RGBA", (8 * 256, 9 * 256))
for i, img in enumerate(cells):
    atlas.paste(img, (i % 8 * 256, i // 8 * 256))
atlas.save(output)

# Simple text glyphs (numbers 0-9 and some symbols) for custom text overlays
chars = "0123456789+-xX$"
# One 12x108 cell per character and row: the text is painted at the height of its row.
text_atlas = Image.new("RGBA", (len(chars) * 12, 6 * 108))
draw = ImageDraw.Draw(text_atlas)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
except OSError:
    font = ImageFont.load_default()

for row in range(6):
    for i, ch in enumerate(chars):
        x, y = i * 12, row * 108 + row * 18
        draw.text((x, y + 2), ch, fill=(255, 255, 255, 255), font=font)
        # Invisible pixel: gives every character the same width (cursor advance 10).
        text_atlas.putpixel((x + 8, y), (0, 0, 0, 1))

text_atlas.save(output.with_name("text_font.png"))
print("Generated font atlases")
