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

    color = CHARACTER_COLORS.get(name, "#F5C99B")
    shift = 12 if phase % 2 else -12

    # Legs
    for x, offset in [(65, shift), (125, -shift)]:
        d.rounded_rectangle(
            (x, 205 + offset, x + 30, 275 + offset),
            radius=12, fill=color,
            outline="#444444", width=3
        )

    # Body and arms
    d.ellipse((45, 95, 175, 230), fill=color)
    d.ellipse((15, 130, 65, 180), fill=color)
    d.ellipse((155, 130, 205, 180), fill=color)

    # Head
    d.ellipse(
        (50, 15, 170, 145),
        fill=color, outline="#444444", width=3
    )

    if name == "robot":
        d.rectangle(
            (65, 35, 155, 120),
            fill="#BDE5F8", outline="#345B75", width=4
        )
        d.line((110, 15, 110, 0), fill="#345B75", width=5)
        d.ellipse((102, 0, 118, 16), fill="#FF6464")

    elif name == "alien":
        d.ellipse((68, 65, 98, 90), fill="#222244")
        d.ellipse((122, 65, 152, 90), fill="#222244")

    elif name == "rabbit":
        d.ellipse((65, 0, 90, 75), fill=color)
        d.ellipse((130, 0, 155, 75), fill=color)

    elif name == "lion":
        d.ellipse((40, 0, 180, 150), fill="#B87532")
        d.ellipse((55, 20, 165, 135), fill=color)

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
        d.ellipse((25, 55, 90, 135), fill="#7895A5")
        d.ellipse((130, 55, 195, 135), fill="#7895A5")
        d.rounded_rectangle(
            (100, 100, 125, 200),
            radius=10, fill=color
        )

    elif name == "bird":
        d.ellipse((20, 115, 100, 180), fill="#E9AD45")
        d.polygon(
            [(155, 85), (205, 100), (155, 110)],
            fill="#F28B45"
        )

    elif name == "wizard":
        d.polygon(
            [(45, 35), (110, 0), (175, 35)],
            fill="#6748A8"
        )

    elif name in ("child", "boy", "girl"):
        d.arc(
            (45, 10, 175, 145),
            180, 360, fill="#49352C", width=10
        )

    # Face
    if name != "alien":
        d.ellipse((82, 78, 93, 90), fill="#222222")
        d.ellipse((127, 78, 138, 90), fill="#222222")

    d.arc(
        (90, 95, 130, 120),
        0, 180, fill="#333333", width=3
    )

    return img


def draw_background(name, frame=0):
    color = BACKGROUND_COLORS.get(name, "#BDE5FF")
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

    elif name == "ocean":
        d.rectangle(
            (0, 500, W, H),
            fill="#278AC4"
        )

        for i in range(8):
            y = 550 + i * 45
            offset = int(
                15 * math.sin(frame * 0.1 + i)
            )
            d.arc(
                (offset, y, W + offset, y + 50),
                0, 180, fill="#BDEFFF", width=4
            )

    elif name == "forest":
        d.rectangle(
            (0, 650, W, H),
            fill="#80BE70"
        )

        for i in range(5):
            x = int(
                (i * 150 - frame * 2) % (W + 180)
            ) - 80

            d.rectangle(
                (x + 40, 430, x + 65, 700),
                fill="#8B6545"
            )
            d.ellipse(
                (x, 330, x + 110, 520),
                fill="#3C9B58"
            )

    elif name == "mountain":
        d.polygon(
            [(0, 700), (180, 280), (360, 700)],
            fill="#7799A5"
        )
        d.polygon(
            [(200, 700), (420, 230), (650, 700)],
            fill="#91ADB8"
        )
        d.rectangle(
            (0, 700, W, H),
            fill="#79B67A"
        )

    elif name in (
        "village", "city", "school",
        "house", "castle"
    ):
        d.rectangle(
            (0, 700, W, H),
            fill="#9BCB7A"
        )

        for i in range(3):
            x = 40 + i * 175

            d.rectangle(
                (x, 380, x + 130, 700),
                fill="#E8C79C"
            )
            d.polygon(
                [
                    (x - 15, 380),
                    (x + 65, 290),
                    (x + 145, 380)
                ],
                fill="#B86B58"
            )
            d.rectangle(
                (x + 45, 570, x + 85, 700),
                fill="#76594B"
            )

    else:
        d.ellipse(
            (350, 100, 460, 210),
            fill="#FFE69B"
        )
        d.rectangle(
            (0, 680, W, H),
            fill="#9BCB7A"
        )

    return img


def draw_object(name, phase=0):
    img = Image.new("RGBA", (150, 180))
    d = ImageDraw.Draw(img)

    if name == "pencil":
        d.polygon(
            [
                (55, 15), (95, 15),
                (95, 145), (75, 175),
                (55, 145)
            ],
            fill="#FFD34D"
        )

    elif name == "book":
        d.rectangle(
            (20, 40, 130, 145),
            fill="#8B6ED6"
        )

    elif name == "clock":
        d.ellipse(
            (20, 25, 130, 135),
            fill="white", outline="#333333", width=5
        )
        d.line((75, 80, 75, 45), fill="#333333", width=4)
        d.line((75, 80, 105, 95), fill="#333333", width=4)

    elif name in ("sun", "moon", "star"):
        color = "#FFE15A"
        if name == "moon":
            color = "#E8E8F2"

        d.ellipse(
            (20, 25, 130, 135),
            fill=color
        )

    elif name == "ball":
        d.ellipse(
            (25, 35, 125, 135),
            fill="#F36B6B"
        )

    elif name == "flower":
        d.ellipse(
            (30, 30, 120, 120),
            fill="#F58DB9"
        )
        d.ellipse(
            (60, 60, 90, 90),
            fill="#FFE15A"
        )

    elif name == "door":
        d.rectangle(
            (30, 15, 120, 175),
            fill="#A56C47"
        )

    elif name == "bag":
        d.rounded_rectangle(
            (30, 55, 120, 155),
            radius=15, fill="#649BE5"
        )

    elif name == "umbrella":
        d.pieslice(
            (10, 10, 140, 120),
            180, 360, fill="#E979A5"
        )
        d.line(
            (75, 65, 75, 160),
            fill="#555555", width=5
        )

    elif name == "tree":
        d.rectangle(
            (65, 85, 85, 175),
            fill="#8B6545"
        )
        d.ellipse(
            (15, 10, 135, 115),
            fill="#3D9B59"
        )

    elif name == "house":
        d.rectangle(
            (25, 65, 125, 160),
            fill="#F2C995"
        )
        d.polygon(
            [(15, 65), (75, 15), (135, 65)],
            fill="#B96B55"
        )

    elif name == "robot":
        d.rounded_rectangle(
            (35, 30, 115, 145),
            radius=12, fill="#8CC7E8"
        )

    elif name == "train":
        d.rounded_rectangle(
            (10, 60, 140, 135),
            radius=12, fill="#E76E5A"
        )

    return img


def render_scene_frame(scene, frame_number, total_frames):
    character_name = scene.get("character", "child")
    background_name = scene.get("background", "village")
    object_name = scene.get("object", "none")
    action = scene.get("action", "stand")
    direction = scene.get("direction", "right")

    progress = frame_number / max(1, total_frames - 1)
    time = frame_number / FPS

    frame = draw_background(
        background_name,
        frame_number
    )

    character = draw_character(
        character_name,
        int(time * 5)
    )

    x = 150
    y = 480

    # Character movement
    if action in ("walk", "run"):
        distance = 330 * progress

        if direction == "left":
            x = int(350 - distance)
        else:
            x = int(-50 + distance)

        bounce = 8 if action == "walk" else 18
        y -= int(
            bounce * abs(math.sin(time * 9))
        )

    elif action == "jump":
        y -= int(
            110 * abs(math.sin(time * 4))
        )

    elif action in ("fly", "float"):
        y -= int(170 * progress)

        if direction == "left":
            x -= int(100 * progress)
        elif direction == "right":
            x += int(100 * progress)

    elif action == "dance":
        x += int(35 * math.sin(time * 5))
        y -= int(
            25 * abs(math.sin(time * 6))
        )

    elif action == "wave":
        x += int(8 * math.sin(time * 5))

    elif action == "appear":
        if progress < 0.3:
            character.putalpha(
                int(255 * progress / 0.3)
            )

    elif action == "disappear":
        if progress > 0.7:
            character.putalpha(
                int(255 * (1 - progress) / 0.3)
            )

    # Add character
    frame.paste(
        character,
        (x, y),
        character
    )

    # Add story object
    if object_name != "none":
        obj = draw_object(object_name)

        object_x = 330
        object_y = 590

        if action in ("float", "fly"):
            object_y -= int(120 * progress)

        frame.paste(
            obj,
            (object_x, object_y),
            obj
        )

    return frame
