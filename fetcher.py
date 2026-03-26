# fetcher.py
import feedparser
import time
import json
import os
import re

# from impit import post

# ----------------------
# Configuration
# ----------------------
SUBREDDITS = ["legaladvice", "smallbusiness", "freelance", "contracts"]
POST_LIMIT = 25
SEEN_FILE = "seen_posts.json"
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; MyRedditBot/0.1; +http://yourwebsite.com/bot)'}

# ----------------------
# Helper functions
# ----------------------
def load_seen_posts():
    """Loads previously seen post URLs from file safely"""
    if os.path.exists(SEEN_FILE):
        try:
            with open(SEEN_FILE, "r") as f:
                data = f.read().strip()
                if data:  # Only try to load if file is not empty
                    return set(json.loads(data))
        except json.JSONDecodeError:
            return set()  # Corrupted file, start fresh
    return set()

def save_seen_posts(seen):
    """Save seen post URLs"""
    with open(SEEN_FILE, "w") as f:
        json.dump(list(seen), f)

def clean_html(raw_html):
    """Remove HTML tags from a string"""
    clean_text = re.sub(r'<.*?>', '', raw_html)
    return clean_text.strip()

# ----------------------
# Fetching posts
# ----------------------
def fetch_posts():
    all_posts = []
    for subreddit in SUBREDDITS:
        url = f"https://www.reddit.com/r/{subreddit}/new/.rss?limit={POST_LIMIT}"
        feed = feedparser.parse(url, request_headers=HEADERS)
        print(f"Subreddit {subreddit}: {len(feed.entries)} posts fetched")  # DEBUG

        for entry in feed.entries:
            cleaned_content = clean_html(entry.summary)

            post = {
                "title": entry.title,
                "content": cleaned_content,          # FULL content
                "preview": cleaned_content[:50],     # for logging
                "url": entry.link,
                "subreddit": subreddit,
                "posted_at": entry.published
            }

            all_posts.append(post)

            print(f"""
Fetched Post:
Title     : {post['title']}
Preview   : {post['preview']}
URL       : {post['url']}
----------------------------------------
""")
    return all_posts
# ----------------------
# Fetch only new posts
# ----------------------
def fetch_new_posts():
    """
    Fetch posts and return ONLY unseen posts.
    This function will be used by main.py
    """
    seen_posts = load_seen_posts()
    all_posts = fetch_posts()
    new_posts = []

    for post in all_posts:
        if post["url"] not in seen_posts:
            new_posts.append(post)
            seen_posts.add(post["url"])

    save_seen_posts(seen_posts)
    return new_posts

# ----------------------
# Example usage for testing
# ----------------------
if __name__ == "__main__":
    print("🚀 Reddit Monitor Started...")
    new_posts = fetch_new_posts()
    print(f"Total new posts fetched: {len(new_posts)}")