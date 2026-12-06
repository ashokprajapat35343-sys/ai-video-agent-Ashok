import os
import shutil
from datetime import datetime
from moviepy import *

# Create folders if needed
os.makedirs("output", exist_ok=True)

# Verify audio
if not os.path.exists("audio"):
    raise Exception("audio folder not found")

audio_files = sorted(
    [f for f in os.listdir("audio") if f.endswith(".mp3")]
)

if not audio_files:
    raise Exception("No MP3 files found")

latest_audio = audio_files[-1]

print(f"Using audio: {latest_audio}")

audio = AudioFileClip(
    os.path.join("audio", latest_audio)
)

# Verify images
if not os.path.exists("images"):
    raise Exception("images folder not found")

images = sorted(
    [f for f in os.listdir("images") if f.endswith(".png")]
)

if not images:
    raise Exception("No PNG files found")

print(f"Using {len(images)} images")

duration = audio.duration / len(images)

clips = []

for img in images:
    clip = (
        ImageClip(os.path.join("images", img))
        .with_duration(duration)
        .resized(height=1920)
    )

    clips.append(clip)

video = concatenate_videoclips(
    clips,
    method="compose"
)

video = video.with_audio(audio)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

video_file = f"output/news_{timestamp}.mp4"

video.write_videofile(
    video_file,
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

with open("latest_video.txt", "w") as f:
    f.write(video_file)

print(f"Video created: {video_file}")
