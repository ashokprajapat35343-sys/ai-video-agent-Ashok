import json
import os
import re
import google.generativeai as genai

# Configure Gemini
genai.configure(
    api_key=os.environ["GEMINI_API_KEY"]
)

model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)

# Read selected story topic
with open("trends.json", "r", encoding="utf-8") as f:
    topics = json.load(f)


def parse_json_response(text):
    """
    Convert Gemini's response into JSON.
    Also handle Markdown code fences.
    """
    text = text.strip()

    text = re.sub(
        r"^```(?:json)?\s*",
        "",
        text,
 *      flags=re.IGNORECASE
    )

    text = re.sub(r"\s*```$", "", text)

    return json.loads(text)


scripts = []

for topic in topics:

    print(f"Generating story and scenes for: {topic}")

    prompt = f"""
You are creating a Hindi animated children's story.

STORY TOPIC:
{topic}

IMPORTANT:
The story MUST follow the selected topic.

Do not automatically create an animal story.

Examples:
- Robot topic: use robots.
- Magical pencil topic: use a child and pencil.
- Alien topic: use an alien.
- Village topic: use children and village scenery.
- Animal topic: use animals.

STORY REQUIREMENTS:
- Hindi narration only
- Suitable for ages 3 to 8
- Approximately 120 to 150 Hindi words
- Simple vocabulary
- Interesting beginning
- Funny or magical events
- One moral lesson
- Happy ending

ANIMATION REQUIREMENTS:
Divide the story into 6 scenes.

Each scene must contain:
1. narration: Hindi narration for that scene
2. character: main visible character
3. background: location
4. object: important visible object
5. action: character movement
6. direction: movement direction

Use these character values:
child, girl, boy, robot, alien,
lion, rabbit, fox, elephant,
wizard, bird, none

Use these background values:
forest, village, city, school,
house, space, moon, castle,
ocean, mountain, sky, magical

Use these action values:
walk, run, jump, fly, float,
talk, wave, appear, disappear,
stand, dance

Use these direction values:
left, right, up, down, none

Use these object values:
pencil, book, clock, tree,
door, bag, umbrella, train,
house, star, sun, moon,
robot, ball, flower, none

Choose the closest available values.

The narration must match the scene's action.

Return ONLY valid JSON.

Required JSON structure:

{{
  "title": "Hindi story title",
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
  "moral": "Hindi moral lesson"
}}

Exactly 6 scenes are required.
Do not include Markdown formatting.
"""

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.7,
            "response_mime_type": "application/json"
        }
    )

    try:
        story_data = parse_json_response(response.text)

        scenes = story_data["scenes"]

        if not isinstance(scenes, list) or len(scenes) != 6:
            raise ValueError(
                "Gemini must return exactly 6 scenes"
            )

        required_fields = [
            "narration",
            "character",
            "background",
            "object",
            "action",
            "direction"
        ]

        for scene in scenes:
            for field in required_fields:
                if not isinstance(scene.get(field), str):
                    raise ValueError(
                        f"Missing or invalid scene field: {field}"
                    )

        # Combine scene narration for existing Edge-TTS
        full_story = " ".join(
            scene["narration"]
            for scene in scenes
        )

        scripts.append({
            "topic": topic,
            "title": story_data.get("title", topic),
            "script": full_story,
            "scenes": scenes,
            "moral": story_data.get("moral", "")
        })

        print("Story scenes generated successfully")

    except (ValueError, KeyError, TypeError) as error:
        print("Failed to process Gemini response:", error)
        raise


# Save story and animation instructions
with open("scripts.json", "w", encoding="utf-8") as f:
    json.dump(
        scripts,
        f,
        ensure_ascii=False,
        indent=2
    )

print("Hindi stories and animation instructions saved!")
