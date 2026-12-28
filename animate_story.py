import math
from PIL import Image, ImageDraw

# Video dimensions: vertical format
W = 540
H = 960
FPS = 12

# Cartoon character colors
COLORS = {
    "lion": ("#E8A53D", "#9C602D"),
    "rabbit": ("#F2F1EE", "#B3AEB0"),
    "fox": ("#E7773C", "#FAE4C9"),
    "elephant": ("#91A8B4", "#738C9B"),
}


def animal(name, phase=0):
    """
    Draw a cartoon animal with alternating leg positions.
    """
    img = Image.new("RGBA", (260, 300))
    d = ImageDraw.Draw(img)

    body, accent = COLORS.get(name, COLORS["rabbit"])

    # Alternate leg positions to simulate walking
    shift = 13 if phase % 2 else -13

    for x, s in [(77, shift), (166, -shift)]:
        d.rounded_rectangle(
            (x, 205 + s, x + 28, 282 + s),
            radius=13,
            fill=body,
            outline="#494047",
            width=3
        )

    # Body
    d.ellipse(
        (43, 100, 219, 245),
        fill=body,
        outline="#494047",
        width=4
    )

    if name == "lion":
        # Mane and head
        d.ellipse((42, 7, 217, 178), fill=accent)
        d.ellipse((63, 35, 195, 167), fill=body)

    elif name == "rabbit":
        # Ears
        d.ellipse(
            (79, 0, 112, 110),
            fill=body,
            outline="#494047",
            width=3
        )
        d.ellipse(
            (150, 0, 183, 110),
            fill=body,
            outline="#494047",
            width=3
        )
        d.ellipse(
            (65, 55, 198, 183),
            fill=body,
            outline="#494047",
            width=3
        )

    elif name == "elephant":
        # Ears, head and trunk
        d.ellipse((24, 64, 120, 181), fill=accent)
        d.ellipse((144, 64, 240, 181), fill=accent)
        d.ellipse((66, 40, 200, 184), fill=body)
        d.rounded_rectangle(
            (165, 121, 203, 231),
            radius=17,
            fill=body
        )

    elif name == "fox":
        # Pointed ears and head
        d.polygon(
            [(65, 88), (78, 6), (119, 68)],
            fill=body
        )
        d.polygon(
            [(146, 68), (184, 6), (202, 93)],
            fill=body
        )
        d.ellipse((65, 60, 200, 180), fill=body)

    # Eyes
    d.ellipse((105, 115, 116, 127), fill="#20252B")
    d.ellipse((160, 115, 171, 127), fill="#20252B")

    # Nose and smile
    d.ellipse((128, 145, 146, 156), fill="#493D3C")
    d.arc(
        (120, 150, 157, 173),
        0,
        180,
        fill="#493D3C",
        width=3
    )

    return img


def background(frame):
    """
    Draw a cartoon forest with moving trees.
    """
    img = Image.new("RGB", (W, H), "#A8DFF0")
    d = ImageDraw.Draw(img)

    # Sun
    d.ellipse((360, 80, 480, 200), fill="#FFE3A1")

    # Ground
    d.rectangle((0, 620, W, H), fill="#9BCB7A")

    # Hills
    d.ellipse((-100, 560, 350, 790), fill="#73AF65")
    d.ellipse((210, 580, 690, 800), fill="#5FA45C")

    # Moving trees
    for i in range(6):
        x = int((i * 165 - frame * 2) % (W + 200)) - 90

        # Trunk
        d.rectangle(
            (x + 36, 440, x + 62, 700),
            fill="#906B4E"
        )

        # Leaves
        d.ellipse(
            (x - 12, 340, x + 114, 520),
            fill="#348A52"
        )

    return img
