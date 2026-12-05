import os
from moviepy import *

audio_files = [
    f for f in os.listdir("audio")
    if f.endswith(".mp3")
]

audio = AudioFileClip(
    f"audio/{audio_files[0]}"
)

images = sorted([
    f for f in os.listdir("images")
    if f.endswith(".png")
])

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
    fps=24
)
