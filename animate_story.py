import math
from PIL import Image, ImageDraw

# Vertical video resolution
W = 540
H = 960
FPS = 12

# Character colors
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

# Background colors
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
    """
    Create a simple cartoon character.
    Alternate leg positions to simulate walking.
    """

    img = Image.new("RGBA", (220, 300))
    d = ImageDraw.Draw(img)

    if name == "none":
        return img

    color = CHARACTER_COLORS.get(
        name, CHARACTER_COLORS["child"]
    )

    shift = 12 if phase % 2 else -12

    # Legs
    d.rounded_rectangle(
        (65, 205 + shift, 95, 275 + shift),
        radius=12,
        fill=color,
        outline="#444444",
        width=3
    )

    d.rounded_rectangle(
        (125, 205 - shift, 155, 275 - shift),
        radius=12,
        fill=color,
        outline="#444444",
        width=3
    )

    # Body
    d.ellipse(
        (45, 95, 175, 230),
        fill=color,
        outline="#444444",
        width=3
    )

    # Arms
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

