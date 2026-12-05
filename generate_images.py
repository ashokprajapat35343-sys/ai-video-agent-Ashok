import json
import os
import google.generativeai as genai

genai.configure(api_key=os.environ["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-1.5-flash")

script = open("script.txt").read()

prompt = f"""
Create 8 cartoon image prompts for this story.

Return JSON:

[
 "prompt1",
 "prompt2"
]

Story:
{script}
"""

response = model.generate_content(prompt)

with open("image_prompts.json", "w") as f:
    f.write(response.text)

print("Image prompts created")
