
from pathlib import Path
from PIL import Image

def load(name):
    return Image.open(f"BigMenus/{name}.png").convert("RGBA")

def cell():
    return Image.new("RGBA", (256, 256))

output = Path("assets/minecraft/textures/gui/container")
output.mkdir(parents=True, exist_ok=True)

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

atlas.save(output / "bigmenus_font.png")

toasts = Image.new("RGBA", (54, 54))

for i in range(1, 10):
    toast = load(f"toast_{i}")
    if toast.size != (18, 18):
        raise ValueError(f"toast_{i}.png debe medir 18x18")
    x = ((i - 1) % 3) * 18
    y = ((i - 1) // 3) * 18
    toasts.paste(toast, (x, y))

toasts.save(output / "toasts_font.png")
