import json
import random

topics = [
    "Cute Panda",
    "Happy Rabbit",
    "Jungle Animals",
    "Friendly Dog",
    "Baby Elephant",
    "Colorful Birds",
    "Farm Animals",
    "Ocean Fish",
    "Butterflies",
    "Teddy Bear"
]

selected_topics = random.sample(topics, 2)

with open("trends.json", "w") as f:
    json.dump(selected_topics, f, indent=2)

print("Topics selected:")
print(selected_topics)
