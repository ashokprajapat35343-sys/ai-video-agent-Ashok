import os
from moviepy import *

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Check audio folder
if not os.path.exists("audio"):
    raise Exception("audio folder not found")

audio_files = [
    f for f in os.listdir("audio")
    if f.endswith(".mp3")
]

if not audio_files:
    raise Exception("No MP3 files found in audio folder")

audio = AudioFileClip(
    f"audio/{audio_files[0]}"
)

# Check images folder
if not os.path.exists("images"):
    raise Exception("images folder not found")

images = sorted([
    f for f in os.listdir("images")
    if f.endswith(".png")
])

if not images:
    raise Exception("No PNG files found in images folder")

duration = audio.duration / len(images)

clips = []

for img in images:
    clip = (
        ImageClip(f"images/{img}")
        .with_duration(duration)
        .resized(height=1920)
    )

    clips.append(clip)

video = concatenate_videoclips(
    clips,
    method="compose"
)

video = video.with_audio(audio)

video.write_videofile(
    "output/test_short.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

print("Video created successfully: output/test_short.mp4")
