import json
import random

topics = [
    "Talking Lion",
    "Brave Rabbit",
    "Magic Elephant",
    "Friendly Dragon",
    "Space Cat",
    "Dancing Panda",
    "Jungle Adventure",
    "Lost Dinosaur",
    "Magic School",
    "Super Turtle",
    "Rainbow Unicorn",
    "Pirate Monkey",
    "Treasure Island",
    "Flying Puppy",
    "Happy Farm",
    "Ocean Adventure",
    "Moon Journey",
    "Chocolate Castle",
    "Robot Friend",
    "Baby Dinosaur"
]

selected_topics = random.sample(topics, 2)

with open("trends.json", "w") as f:
    json.dump(selected_topics, f, indent=2)

print("Topics selected:")
print(selected_topics)
