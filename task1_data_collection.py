import requests
import time
import json
import os
from datetime import datetime

# ------------------------------------------
# API URLs
# ------------------------------------------
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

headers = {
    "User-Agent": "TrendPulse/1.0"
}

# ------------------------------------------
# Category keywords
# ------------------------------------------
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "book", "show", "award", "streaming"]
}

# ------------------------------------------
# Function to assign category
# ------------------------------------------
def get_category(title):
    title = title.lower()
    for category, keywords in categories.items():
        for word in keywords:
            if word in title:
                return category
    return None


# ------------------------------------------
# Step 1: Fetch top story IDs
# ------------------------------------------
try:
    response = requests.get(TOP_STORIES_URL, headers=headers, timeout=5)
    story_ids = response.json()[:500]   # ✅ optimized for VS Code
except Exception as e:
    print("Error fetching top stories:", e)
    exit()


# ------------------------------------------
# Step 2: Collect stories
# ------------------------------------------
results = []
category_count = {cat: 0 for cat in categories}

for category in categories:
    print(f"\nFetching category: {category}")

    for story_id in story_ids:

        # stop when 25 per category
        if category_count[category] >= 25:
            break

        try:
            res = requests.get(ITEM_URL.format(story_id), headers=headers, timeout=5)
            story = res.json()

            # skip invalid stories
            if not story or "title" not in story:
                continue

            detected = get_category(story["title"])

            if detected == category:
                data = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                results.append(data)
                category_count[category] += 1

                print(f"{category}: {category_count[category]} collected")

            # small delay to reduce API errors
            time.sleep(0.01)

        except:
            continue

    # required delay after each category
    time.sleep(2)


# ------------------------------------------
# Step 3: Ensure minimum 100 stories
# ------------------------------------------
if len(results) < 100:
    print("\nFilling extra stories...")

    for story_id in story_ids:
        if len(results) >= 110:
            break

        try:
            res = requests.get(ITEM_URL.format(story_id), headers=headers, timeout=5)
            story = res.json()

            if not story or "title" not in story:
                continue

            data = {
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": "general",
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            results.append(data)

        except:
            continue


# ------------------------------------------
# Step 4: Save JSON file
# ------------------------------------------
if not os.path.exists("data"):
    os.makedirs("data")

filename = datetime.now().strftime("data/trends_%Y%m%d.json")

with open(filename, "w") as f:
    json.dump(results, f, indent=4)


# ------------------------------------------
# Final output
# ------------------------------------------
print("\nDone ✅")
print(f"Collected {len(results)} stories.")
print(f"Saved to {filename}")