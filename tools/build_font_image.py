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

atlas = Image.new("RGBA", (1024, 1024))
for i, img in enumerate(cells):
    atlas.paste(img, (i % 4 * 256, i // 4 * 256))
atlas.save(output)

# Toast atlas (9 pieces) + nop row below
toasts = Image.new("RGBA", (54, 72))
for i in range(1, 10):
    toast = load(f"toast_{i}")
    if toast.size != (18, 18):
        raise ValueError(f"toast_{i}.png debe medir 18x18")
    x = ((i - 1) % 3) * 18
    y = ((i - 1) // 3) * 18
    toasts.paste(toast, (x, y))

# Add nop row below the toasts
nop_row = load("bigmenus_nop").resize((18, 18))
for col in range(3):
    toasts.paste(nop_row, (col * 18, 54))

toasts.save(output.with_name("toasts_font.png"))

# Simple text glyphs (numbers 0-9 and some symbols) for custom text overlays
text_atlas = Image.new("RGBA", (180, 18))
draw = ImageDraw.Draw(text_atlas)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
except:
    font = ImageFont.load_default()

chars = "0123456789+-xX$"
for i, ch in enumerate(chars):
    draw.text((i * 12 + 2, 2), ch, fill=(255, 255, 255, 255), font=font)

text_atlas.save(output.with_name("text_font.png"))
print("Generated font atlases")
