from gtts import gTTS
import json
import os
import shutil

# Clean old audio
if os.path.exists("audio"):
    shutil.rmtree("audio")

os.makedirs("audio")

with open("scripts.json", "r") as f:
    scripts = json.load(f)

# Use first script only
script = scripts[0]

tts = gTTS(
    text=script["script"],
    lang="en"
)

tts.save("audio/news.mp3")

print("Voice generated")
