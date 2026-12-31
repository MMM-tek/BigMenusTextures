import sys
from PIL import Image

# The plugin needs every icon to be 16 pixels wide for the game, whatever is drawn in it.
for name in ("settings", "items", "statistics", "trophy"):
    icon = Image.open(f"BigMenus/profile/{name}.png").convert("RGBA")
    if icon.width > 16 or icon.height > 12:
        raise ValueError(f"profile/{name}.png must be 16x12 or smaller")
    out = Image.new("RGBA", (16, 12))
    out.paste(icon, ((16 - icon.width) // 2, (12 - icon.height) // 2))
    r, g, b, a = out.getpixel((15, 0))
    if a == 0:
        out.putpixel((15, 0), (0, 0, 0, 1))  # invisible, marks the right edge
    out.save(f"{sys.argv[1]}/button_{name}.png")
