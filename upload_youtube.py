import os
import json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# Read latest generated video
with open("latest_video.txt", "r") as f:
    VIDEO_FILE = f.read().strip()

# Read topic for video title
topics = json.load(open("trends.json"))
video_topic = topics[0]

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

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": f"{video_topic} | बच्चों की मजेदार हिंदी कहानी",
            "description": f"Latest update about {video_topic}",
            "categoryId": "25"
        },
        "status": {
            "privacyStatus": "public"
        }
    },
    media_body=MediaFileUpload(VIDEO_FILE)
)

response = request.execute()

print("Video Uploaded Successfully")
print("Video ID:", response["id"])
