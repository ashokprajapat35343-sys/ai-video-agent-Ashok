import math
from PIL import Image, ImageDraw

W = 540
H = 960
FPS = 12

CHARACTER_COLORS = {
    "child": "#F5C99B",
    "boy": "#F5C99B",
    "girl": "#F5C99B",
    "robot": "#8CC7E8",
    "alien": "#88D878",
    "lion": "#E9A447",
    "rabbit": "#F0F0F0",
    "fox": "#E87939",
    "elephant": "#91A8B4",
    "wizard": "#B69BE8",
    "bird": "#F5D45B",
    "none": "#CCCCCC"
}

BACKGROUND_COLORS = {
    "forest": "#A8DFF0",
    "village": "#BDE5FF",
    "city": "#A6D9F5",
    "school": "#F6E5B5",
    "house": "#F8E5CE",
    "space": "#101B42",
    "moon": "#27345F",
    "castle": "#BBD5F5",
    "ocean": "#80CFE8",
    "mountain": "#C7E5F5",
    "sky": "#9EDBFF",
    "magical": "#DCC6FF"
}


def draw_character(name, phase=0):
    img = Image.new("RGBA", (220, 300))
    d = ImageDraw.Draw(img)

    if name == "none":
        return img

    color = CHARACTER_COLORS.get(
        name, CHARACTER_COLORS["child"]
    )

    shift = 12 if phase % 2 else -12

    # Moving legs
    for x, offset in [(65, shift), (125, -shift)]:
        d.rounded_rectangle(
            (x, 205 + offset, x + 30, 275 + offset),
            radius=12,
            fill=color,
            outline="#444444",
            width=3
        )

    # Body and arms
    d.ellipse(
        (45, 95, 175, 230),
        fill=color,
        outline="#444444",
        width=3
    )
    d.ellipse((15, 130, 65, 180), fill=color)
    d.ellipse((155, 130, 205, 180), fill=color)

    # Head
    d.ellipse(
        (50, 15, 170, 145),
        fill=color,
        outline="#444444",
        width=3
    )

    if name == "robot":
        d.rectangle(
            (65, 35, 155, 120),
            fill="#BDE5F8",
            outline="#345B75",
            width=4
        )
        d.line(
            (110, 15, 110, 0),
            fill="#345B75",
            width=5
        )
        d.ellipse(
            (102, 0, 118, 16),
            fill="#FF6464"
        )

    elif name == "alien":
        d.ellipse((68, 65, 98, 90), fill="#222244")
        d.ellipse((122, 65, 152, 90), fill="#222244")

    elif name == "rabbit":
        d.ellipse(
            (65, 0, 90, 75),
            fill=color,
            outline="#444444"
        )
        d.ellipse(
            (130, 0, 155, 75),
            fill=color,
            outline="#444444"
        )

    elif name == "lion":
        d.ellipse(
            (40, 0, 180, 150),
            fill="#B87532"
        )
        d.ellipse(
            (55, 20, 165, 135),
            fill=color
        )

    elif name == "fox":
        d.polygon(
            [(50, 55), (65, 0), (100, 45)],
            fill=color
        )
        d.polygon(
            [(120, 45), (155, 0), (170, 55)],
            fill=color
        )

    elif name == "elephant":
        d.ellipse(
            (25, 55, 90, 135),
            fill="#7895A5"
        )
        d.ellipse(
            (130, 55, 195, 135),
            fill="#7895A5"
        )
        d.rounded_rectangle(
            (100, 100, 125, 200),
            radius=10,
            fill=color
        )

    elif name == "bird":
        d.ellipse(
            (20, 115, 100, 180),
            fill="#E9AD45"
        )
        d.polygon(
            [(155, 85), (205, 100), (155, 110)],
            fill="#F28B45"
        )

    elif name == "wizard":
        d.polygon(
            [(45, 35), (110, 0), (175, 35)],
            fill="#6748A8"
        )

    elif name == "girl":
        d.arc(
            (45, 10, 175, 145),
            180, 360,
            fill="#49352C",
            width=12
        )

    elif name in ("child", "boy"):
        d.arc(
            (55, 15, 165, 90),
            180, 360,
            fill="#49352C",
            width=10
        )

    # Face
    if name != "alien":
        d.ellipse((82, 78, 93, 90), fill="#222222")
        d.ellipse((127, 78, 138, 90), fill="#222222")

    d.arc(
        (90, 95, 130, 120),
        0, 180,
        fill="#333333",
        width=3
    )

    return img


def draw_background(name, frame=0):
    color = BACKGROUND_COLORS.get(
        name, BACKGROUND_COLORS["village"]
    )

    img = Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(img)

    if name in ("space", "moon"):
        for i in range(35):
            x = (i * 97) % W
            y = (i * 137) % 650
            d.ellipse(
                (x, y, x + 4, y + 4),
                fill="white"
            )

        if name == "moon":
            d.ellipse(
                (-100, 570, 650, 1150),
                fill="#A8A9B5"
            )
