import json
import os
import google.generativeai as genai

# Gemini configuration
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)

# Read selected topic
with open("trends.json", "r", encoding="utf-8") as f:
    topics = json.load(f)

CHARACTERS = [
    "child", "girl", "boy", "robot", "alien",
    "lion", "rabbit", "fox", "elephant",
    "wizard", "bird", "none"
]

BACKGROUNDS = [
    "forest", "village", "city", "school",
    "house", "space", "moon", "castle",
    "ocean", "mountain", "sky", "magical"
]

OBJECTS = [
    "pencil", "book", "clock", "tree",
    "door", "bag", "umbrella", "train",
    "house", "star", "sun", "moon",
    "robot", "ball", "flower", "none"
]

ACTIONS = [
    "walk", "run", "jump", "fly", "float",
    "talk", "wave", "appear", "disappear",
    "stand", "dance"
]

DIRECTIONS = [
    "left", "right", "up", "down", "none"
]


def parse_response(text):
    text = text.strip()

    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    return json.loads(text.strip())


def validate_scene(scene):
    """
    Validate Gemini scene data.

    Unsupported animation values are replaced with
    safe defaults instead of stopping the workflow.
    """

    allowed = {
        "character": CHARACTERS,
        "background": BACKGROUNDS,
        "object": OBJECTS,
        "action": ACTIONS,
        "direction": DIRECTIONS
    }

    defaults = {
        "character": "child",
        "background": "village",
        "object": "none",
        "action": "stand",
        "direction": "none"
    }

    if not isinstance(scene, dict):
        raise ValueError("Scene must be a JSON object")

    narration = scene.get("narration")

    if not isinstance(narration, str):
        raise ValueError("Scene narration is missing")

    if not narration.strip():
        raise ValueError("Scene narration cannot be empty")

    for field, choices in allowed.items():

        value = scene.get(field)

        if value not in choices:

            print(
                f"Unsupported {field}: {value}. "
                f"Using {defaults[field]} instead."
            )

            scene[field] = defaults[field]

    return scene


scripts = []

for topic in topics:

    print("Generating story:", topic)

    prompt = f"""
Create a Hindi animated story for children aged 3-8.

Topic: {topic}

Rules:
- Follow the topic exactly.
- Use appropriate characters and locations.
- Do not introduce unrelated animals.
- Write 120-150 Hindi words in total.
- Include a moral lesson and happy ending.
- Divide the story into exactly 6 scenes.
- Each scene must describe visible action.
- Keep characters consistent across scenes.
- The narration must match the visible animation.

Return only valid JSON with this structure:

{{
  "title": "Hindi title",
  "scenes": [
    {{
      "narration": "Hindi narration",
      "character": "child",
      "background": "village",
      "object": "pencil",
      "action": "walk",
      "direction": "right"
    }}
  ],
  "moral": "Hindi moral"
}}

The scenes array must contain exactly 6 objects.

Allowed character values: {", ".join(CHARACTERS)}
Allowed background values: {", ".join(BACKGROUNDS)}
Allowed object values: {", ".join(OBJECTS)}
Allowed action values: {", ".join(ACTIONS)}
Allowed direction values: {", ".join(DIRECTIONS)}

IMPORTANT:
- Use only the allowed animation values.
- Do not invent unsupported object names.
- If no suitable object exists, use "none".
- Keep the main character consistent.
- Do not include Markdown formatting.
"""

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.7,
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise RuntimeError(
            "Gemini returned an empty response"
        )

    data = parse_response(response.text)

    scenes = data.get("scenes")

    if not isinstance(scenes, list):
        raise ValueError(
            "Scenes must be a list"
        )

    if len(scenes) != 6:
        raise ValueError(
            "Gemini must return exactly 6 scenes"
        )

    # Validate all animation scenes
    validated_scenes = []

    for scene in scenes:

        validated_scene = validate_scene(scene)

        validated_scenes.append(validated_scene)

    # Combine narration for existing Edge-TTS
    full_story = " ".join(
        scene["narration"].strip()
        for scene in validated_scenes
    )

    scripts.append({
        "topic": topic,
        "title": data.get("title", topic),
        "script": full_story,
        "scenes": validated_scenes,
        "moral": data.get("moral", "")
    })

    print(
        "Generated 6 animation scenes successfully"
    )


# Save story for narration and animation
with open("scripts.json", "w", encoding="utf-8") as f:

    json.dump(
        scripts,
        f,
        ensure_ascii=False,
        indent=2
    )

print(
    "Story generation completed successfully!"
)
