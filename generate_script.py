import json
import os
import google.generativeai as genai

genai.configure(
    api_key=os.environ["GEMINI_API_KEY"]
)

model = genai.GenerativeModel(
    "models/gemini-3.5-flash-lite"
)

topics = json.load(
    open("trends.json", "r")
)

scripts = []

for topic in topics:

    print(f"Generating script for: {topic}")

    prompt = f"""
Create a 1 minute children's cartoon story.

Topic: {topic}

Requirements:
- Hindi language only
- Age 3-8 years
- Cute animal characters
- Funny and emotional
- Simple vocabulary
- One moral lesson
- Happy ending
- 120-150 words

Return only the story.
"""

    response = model.generate_content(prompt)

    scripts.append({
        "topic": topic,
        "script": response.text
    })

with open("scripts.json", "w") as f:
    json.dump(
        scripts,
        f,
        indent=2
    )

print("Scripts generated successfully")
