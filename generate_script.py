import json
import os

import google.generativeai as genai


# Configure Gemini API
genai.configure(
    api_key=os.environ["GEMINI_API_KEY"]
)

# Gemini model
model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)


def parse_json_response(text):
    """
    Convert Gemini response into JSON.
    Remove Markdown code fences if present.
    """

    text = text.strip()

    if text.startswith("```json"):
        text = text[7:]

    elif text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    return json.loads(text.strip())


# Read selected Hindi story topics
with open("trends.json", "r", encoding="utf-8") as f:
    topics = json.load(f)


scripts = []

for topic in topics:

    print(f"Generating Hindi story for: {topic}")

    prompt = f"""
You are a professional Hindi children's cartoon storyteller.

Create a 1-minute animated story based on this topic:

{topic}

IMPORTANT RULES:
- The story MUST match the given topic.
- Do not automatically use animal characters.
- A robot story must show robots.
- A magical pencil story must show a pencil.
- An alien story must show an alien.
- A village story must use a village setting.
- Animal stories should use appropriate animals.

STORY REQUIREMENTS:
- Hindi narration only.
- Suitable for children aged 3 to 8.
- Approximately 120 to 150 Hindi words.
- Simple and engaging language.
- Funny, emotional or magical events.
- One moral lesson.
- Happy ending.

ANIMATION REQUIREMENTS:
Divide the story into exactly 6 scenes.

Each scene must contain:
- narration
- character
- background
- object
- action
- direction

Allowed characters:
child, girl, boy, robot, alien,
lion, rabbit, fox, elephant,
wizard, bird, none

Allowed backgrounds:
forest, village, city, school,
house, space, moon, castle,
ocean, mountain, sky, magical

Allowed objects:
pencil, book, clock, tree,
door, bag, umbrella, train,
house, star, sun, moon,
robot, ball, flower, none

Allowed actions:
walk, run, jump, fly, float,
talk, wave, appear, disappear,
stand, dance

Allowed directions:
left, right, up, down, none

Choose the most appropriate values for each scene.

IMPORTANT:
- The narration must describe what happens visually.
- Use characters and objects relevant to the topic.
- Keep the same main character across scenes when appropriate.
- Each scene should represent a different part of the story.
- Do not introduce unrelated animals or objects.

Return ONLY valid JSON.

Required JSON format:

{{
  "title": "Hindi story title",
  "scenes": [
    {{
      "narration": "Hindi narration for scene",
      "character": "child",
      "background": "village",
      "object": "pencil",
      "action": "walk",
      "direction": "right"
    }}
  ],
  "moral": "Hindi moral lesson"
}}

The scenes array MUST contain exactly 6 scenes.
Do not include Markdown formatting.
"""

    # Generate story using Gemini
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.7,
            "response_mime_
