import os
import json

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


# Read the latest generated animated video
with open("latest_video.txt", "r", encoding="utf-8") as f:
    VIDEO_FILE = f.read().strip()

if not os.path.exists(VIDEO_FILE):
    raise FileNotFoundError(
        f"Video file not found: {VIDEO_FILE}"
    )


# Read the Hindi story topic
with open("trends.json", "r", encoding="utf-8") as f:
    topics = json.load(f)

video_topic = topics[0]


# YouTube authentication
creds = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YOUTUBE_CLIENT_ID"],
    client_secret=os.environ["YOUTUBE_CLIENT_SECRET"]
)


youtube = build(
    "youtube",
    "v3",
    credentials=creds
)


# Video metadata
video_title = (
    f"{video_topic} | बच्चों की मजेदार हिंदी कहानी"
)

video_description = (
    f"🌟 {video_topic}\n\n"
    "बच्चों के लिए मजेदार हिंदी एनिमेटेड कहानी।\n\n"
    "इस वीडियो में देखें प्यारे कार्टून किरदारों "
    "की रोमांचक कहानी।\n\n"
    "नई हिंदी कहानियों के लिए चैनल सब्सक्राइब करें।\n\n"
    "#HindiCartoon #HindiStories #KidsStories "
    "#Animation #HindiKahani"
)


# Upload animated video
request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": video_title,
            "description": video_description,
            "categoryId": "1"
        },
        "status": {
            "privacyStatus": "public",
            "selfDeclaredMadeForKids": True
        }
    },
    media_body=MediaFileUpload(
        VIDEO_FILE,
        mimetype="video/mp4",
        resumable=True
    )
)


response = None

while response is None:
    status, response = request.next_chunk()

    if status:
        print(
            f"Upload progress: "
            f"{int(status.progress() * 100)}%"
        )


print("Animated video uploaded successfully!")
print("Video ID:", response["id"])
print("Video title:", video_title)
