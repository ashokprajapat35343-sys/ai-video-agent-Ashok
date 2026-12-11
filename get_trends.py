import json
import random

topics = [
    "Baby Dragon Learns to Fly",
    "Lost Puppy Finds a Home",
    "Tiny Panda Saves the Forest",
    "Baby Elephant's First Adventure",
    "Magical Cat in Wonderland",
    "Rabbit and the Golden Carrot",
    "Dinosaur Meets Modern City",
    "Little Fox and the Moon",
    "Penguin's Journey to Friendship",
    "Brave Puppy Rescues a Kitten",
    "Baby Unicorn's Magic Day",
    "The Smart Crow's Treasure Hunt",
    "Tiny Turtle Wins the Race",
    "Monkey Discovers a Secret Temple",
    "Baby Lion Becomes King",
    "Cat Opens a Coffee Shop",
    "Panda and the Magic Bamboo",
    "Elephant's Birthday Surprise",
    "Dog Travels Through Time",
    "The Flying Rabbit Adventure"
]

selected_topics = random.sample(topics, 2)

with open("trends.json", "w") as f:
    json.dump(selected_topics, f, indent=2)

print("Topics selected:")
print(selected_topics)
