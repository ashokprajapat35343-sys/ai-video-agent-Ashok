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
Create a 45-60 second YouTube Shorts news script.

Topic: {topic}

Requirements:
- Catchy hook
- Simple English
- Interesting facts
- Short sentences
- End with a CTA

Return only the script.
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
