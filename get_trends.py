import json
import random
import os

# List of Hindi cartoon story topics
topics = [
    "जादुई पेंसिल और गरीब बच्चे की कहानी",
    "चाँद पर पहुँचा छोटा रोबोट",
    "बोलने वाला जादुई पेड़",
    "समय रोकने वाली अनोखी घड़ी",
    "रहस्यमयी स्कूल का बंद कमरा",
    "एक बच्चे की अदृश्य होने की शक्ति",
    "जादुई जूते और आसमान की सैर",
    "समुद्र के नीचे छिपा सोने का महल",
    "रोबोट और इंसान की अनोखी दोस्ती",
    "एक गाँव जहाँ कभी रात नहीं होती",
    "जादुई किताब से निकला जिन्न",
    "आसमान से गिरा रहस्यमयी अंडा",
    "छोटा वैज्ञानिक और उसकी टाइम मशीन",
    "चॉकलेट से बना अनोखा शहर",
    "बादलों के ऊपर बसा जादुई गाँव",
    "एक बच्चे को मिला उड़ने वाला बैग",
    "रहस्यमयी गुफा और सात दरवाजे",
    "बोलने वाला आईना और उसका रहस्य",
    "जंगल में खोया जादुई मोबाइल",
    "एक दिन के लिए राजा बना गरीब बच्चा",
    "रंग बदलने वाला अनोखा घर",
    "धरती पर आया छोटा एलियन",
    "जादुई ट्रेन और अनजान दुनिया",
    "सपनों की दुनिया में फँसा बच्चा",
    "पहाड़ के अंदर छिपा रहस्यमयी शहर",
    "भविष्य से आया रोबोट दोस्त",
    "जादुई छाता और उड़ता हुआ शहर",
    "पानी के अंदर रहने वाला अनोखा परिवार",
    "एक बच्चा जिसने सूरज को बचाया",
    "रहस्यमयी दरवाजा जो दूसरी दुनिया में खुलता है"
]

# File to store previously used topics
HISTORY_FILE = "used_topics.json"

# Load previously used topics
if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        used_topics = json.load(f)
else:
    used_topics = []

# Find unused topics
available_topics = [
    topic for topic in topics
    if topic not in used_topics
]

# Check if enough topics are available
if len(available_topics) < 2:
    print("All topics have been used!")
    print("Please add new Hindi topics.")
    raise SystemExit(1)

# Select 2 new topics
selected_topics = random.sample(available_topics, 2)

# Update used topics history
used_topics.extend(selected_topics)

# Save used topics
with open(HISTORY_FILE, "w", encoding="utf-8") as f:
    json.dump(used_topics, f, ensure_ascii=False, indent=2)

# Save selected topics for video generation
with open("trends.json", "w", encoding="utf-8") as f:
    json.dump(selected_topics, f, ensure_ascii=False, indent=2)

print("New topics selected:")
for topic in selected_topics:
    print(topic)

print(f"Total used topics: {len(used_topics)}")
print(f"Remaining topics: {len(available_topics) - 2}")
