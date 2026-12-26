"""Draws BigMenus/profile.png (background of /profile) once. After that, edit the PNG by hand if you like;
running this again overwrites it."""
from PIL import Image, ImageDraw

BODY, LIGHT, DARK, BLACK = (198, 198, 198, 255), (255, 255, 255, 255), (85, 85, 85, 255), (0, 0, 0, 255)
PANEL, ICON = (33, 33, 33, 255), (110, 110, 110, 255)

tab = Image.open("BigMenus/bigmenus_54_gui.png").convert("RGBA")
top = 5 * 18 + 17                      # five rows, cut like a vanilla chest
art = Image.new("RGBA", (256, 256))
art.paste(tab.crop((0, 0, 176, top)), (0, 0))
art.paste(tab.crop((0, 126, 176, 222)), (0, top))
d = ImageDraw.Draw(art)
d.rectangle((3, 17, 172, top - 1), fill=BODY)   # no slot squares in the top area

def button(x, y, w, h):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=BLACK)
    d.rectangle((x + 1, y + 1, x + w - 2, y + h - 2), fill=DARK)
    d.rectangle((x + 1, y + 1, x + w - 3, y + h - 3), fill=LIGHT)
    d.rectangle((x + 2, y + 2, x + w - 3, y + h - 3), fill=BODY)

def pixels(x, y, rows, color):
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == "#":
                d.point((x + i, y + j), fill=color)

# close and info
button(9, 19, 14, 14)
pixels(13, 23, ["##..##", "######", ".####.", ".####.", "######", "##..##"], ICON)
button(153, 19, 14, 14)
pixels(158, 22, [".##.", ".##.", "....", "###.", ".##.", ".##.", "####"], ICON)

# dark panel, rows 2 to 4
d.rounded_rectangle((7, 36, 168, 87), radius=3, fill=PANEL, outline=BLACK)
d.rounded_rectangle((8, 37, 167, 86), radius=2, outline=DARK, width=2)

# generic icons on the right: video, live, chat
pixels(153, 40, ["########....", "########..##", "########.###", "############",
                 "########.###", "########..##", "########...."], (230, 120, 60, 255))
pixels(153, 57, ["#..#....#..#", "#.#..##..#.#", "#.#.####.#.#", "#.#..##..#.#", "#..#.##.#..#",
                 ".....##.....", "....####...."], (90, 200, 180, 255))
pixels(153, 75, [".##########.", "############", "##.##.##.###", "############", ".##########.",
                 "..##........", ".##........."], (220, 190, 80, 255))

# four buttons: settings, items, statistics, trophy
for x in (8, 44, 98, 134):
    button(x, 91, 34, 14)
pixels(20, 93, ["...##.....", ".#.##.#...", "..####....", "###..###..", "###..###..",
                "..####....", ".#.##.#...", "...##....."], ICON)
pixels(56, 94, [".########.", "##########", "####..####", "#........#", "####..####", "##########",
                "##########"], ICON)
pixels(110, 94, ["#.........", "#.......##", "#....##.##", "#....##.##", "#.##.##.##", "#.##.##.##",
                 "##########"], ICON)
pixels(146, 93, ["##########", "#.######.#", "#.######.#", ".########.", "...####...", "....##....",
                 "....##....", "..######.."], ICON)
art.save("BigMenus/profile.png")
