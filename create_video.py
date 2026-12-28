import json
import math
import shutil
import subprocess
import tempfile

from datetime import datetime
from pathlib import Path

from animate_story import FPS, render_scene_frame


# Get audio duration using FFprobe
def get_audio_duration(audio_file):

    result = subprocess.check_output(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(audio_file)
        ],
        text=True
    )

    return float(result.strip())


def main():

    print("Starting story-based 2D animation...")

    # Check required tools
    for program in ["ffmpeg", "ffprobe"]:

        if not shutil.which(program):
            raise RuntimeError(
                f"{program} is not installed"
            )

    # Read Hindi narration
    audio_file = Path("audio/story.mp3")

    if not audio_file.exists():
        raise FileNotFoundError(
            "Hindi narration not found: audio/story.mp3"
        )

    # Read Gemini story and scene instructions
    script_file = Path("scripts.json")

    if not script_file.exists():
        raise FileNotFoundError(
            "scripts.json not found"
        )

    with open(
        script_file,
        "r",
        encoding="utf-8"
    ) as f:
        scripts = json.load(f)

    if not scripts:
        raise RuntimeError(
            "No story found in scripts.json"
        )

    story_data = scripts[0]

    scenes = story_data.get("scenes", [])

    if not scenes:
        raise RuntimeError(
            "No animation scenes found in scripts.json"
        )

    print("Story:", story_data.get("title", "Hindi Story"))
    print("Total scenes:", len(scenes))

    # Get narration duration
    audio_duration = get_audio_duration(audio_file)

    print("Audio duration:", audio_duration)

    # Calculate total video frames
    total_frames = max(
        len(scenes),
        math.ceil(audio_duration * FPS)
    )

    # Allocate scene durations based on narration length.
    # This approximates timing because the narration is
    # currently generated as one complete MP3.
    weights = [
        max(1, len(scene.get("narration", "").strip()))
        for scene in scenes
    ]

    total_weight = sum(weights)

    # Give every scene at least one frame.
    remaining_frames = total_frames - len(scenes)

    exact_allocations = [
        remaining_frames * weight / total_weight
        for weight in weights
    ]

    scene_frames = [
        1 + math.floor(value)
        for value in exact_allocations
    ]

    # Distribute remaining frames fairly
    leftover = total_frames - sum(scene_frames)

    fractions = sorted(
        range(len(scenes)),
        key=lambda i: (
            exact_allocations[i] -
            math.floor(exact_allocations[i])
        ),
        reverse=True
    )

    for i in fractions[:leftover]:
        scene_frames[i] += 1

    print("Scene frame allocations:", scene_frames)

    # Create output directory
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    video_file = (
        output_dir / f"news_{timestamp}.mp4"
    )

    # Generate scene-based animation
    with tempfile.TemporaryDirectory() as temp_dir:

        frames_dir = Path(temp_dir)

        frame_number = 0

        for scene_index, scene in enumerate(scenes):

            frames_in_scene = scene_frames[scene_index]

            print(
                f"Rendering scene {scene_index + 1}"
                f"/{len(scenes)}"
            )

            print(
                "Character:",
                scene.get("character", "child")
            )

            print(
                "Background:",
                scene.get("background", "village")
            )

            print(
                "Action:",
                scene.get("action", "stand")
            )

            # Generate each frame of this scene
            for local_frame in range(frames_in_scene):

                frame = render_scene_frame(
                    scene,
                    local_frame,
                    frames_in_scene
                )

                frame_path = (
                    frames_dir /
                    f"{frame_number:06d}.jpg"
                )

                frame.save(
                    frame_path,
                    quality=85
                )

                frame_number += 1

        print("Animation frames generated:", frame_number)

        # Combine animation and Hindi narration
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel", "error",
                "-framerate", str(FPS),
                "-i", str(frames_dir / "%06d.jpg"),
                "-i", str(audio_file),
                "-c:v", "libx264",
                "-pix_fmt", "yuv420p",
                "-c:a", "aac",
                "-shortest",
                "-movflags", "+faststart",
                str(video_file)
            ],
            check=True
        )

    # Verify output exists
    if not video_file.exists():
        raise RuntimeError(
            "Video generation failed"
        )

    if video_file.stat().st_size == 0:
        raise RuntimeError(
            "Generated video is empty"
        )

    # Save filename for existing YouTube upload script
    Path("latest_video.txt").write_text(
        str(video_file),
        encoding="utf-8"
    )

    print("=================================")
    print("Animated video created successfully!")
    print("Video:", video_file)
    print("=================================")


if __name__ == "__main__":
    main()
