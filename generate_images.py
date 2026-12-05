import os
import requests

ACCESS_KEY = os.environ["UNSPLASH_ACCESS_KEY"]

os.makedirs("images", exist_ok=True)

query = "technology"

headers = {
    "Authorization": f"Client-ID {ACCESS_KEY}"
}

url = (
    f"https://api.unsplash.com/search/photos"
    f"?query={query}"
    f"&per_page=8"
)

response = requests.get(url, headers=headers)
data = response.json()

for i, photo in enumerate(data["results"][:8], start=1):

    image_url = photo["urls"]["regular"]

    img = requests.get(image_url).content

    with open(f"images/scene{i}.png", "wb") as f:
        f.write(img)

print("Images downloaded")
