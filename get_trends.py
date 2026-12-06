import json
import random

topics = [
    "Artificial Intelligence",
    "OpenAI",
    "Google Gemini",
    "Microsoft Copilot",
    "SpaceX",
    "NASA",
    "Bitcoin",
    "Ethereum",
    "Cybersecurity",
    "Technology News",
    "Robotics",
    "Quantum Computing"
]

selected_topics = random.sample(topics, 2)

with open("trends.json", "w") as f:
    json.dump(selected_topics, f, indent=2)

print("Topics selected:")
print(selected_topics)
