import json
import os
import asyncio
import edge_tts

os.makedirs("audio", exist_ok=True)

with open("scripts.json", "r", encoding="utf-8") as f:
    scripts = json.load(f)

story = scripts[0]["script"]

VOICE = "hi-IN-SwaraNeural"

async def generate_voice():
    communicate = edge_tts.Communicate(
        text=story,
        voice=VOICE
    )

    await communicate.save(
        "audio/story.mp3"
    )

asyncio.run(generate_voice())

print("Hindi voice generated successfully")
