# fetcher.py

import feedparser
import re
from mongodb_client import post_collection

# ----------------------
# Configuration
# ----------------------
SUBREDDITS = ["legaladvice", "smallbusiness", "freelance", "contracts"]
POST_LIMIT = 25

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (compatible; MyRedditBot/0.1; +http://yourwebsite.com/bot)'
}

# ----------------------
# Helper functions
# ----------------------
def load_seen_posts():
    """
    Load already stored post URLs from MongoDB
    """
    urls = post_collection.distinct("url")
    return set(urls)


def save_seen_posts(new_posts):
    """
    Save new posts into MongoDB
    """
    if new_posts:
        post_collection.insert_many(new_posts)


def clean_html(raw_html):
    """
    Remove HTML tags from content
    """
    clean_text = re.sub(r'<.*?>', '', raw_html)
    return clean_text.strip()


# ----------------------
# Fetching posts
# ----------------------
def fetch_posts():
    """
    Fetch posts from multiple subreddits using RSS
    """
    all_posts = []

    for subreddit in SUBREDDITS:
        url = f"https://www.reddit.com/r/{subreddit}/new/.rss?limit={POST_LIMIT}"
        feed = feedparser.parse(url, request_headers=HEADERS)

        print(f"Subreddit {subreddit}: {len(feed.entries)} posts fetched")

        for entry in feed.entries:
            cleaned_content = clean_html(entry.summary)

            post = {
                "title": entry.title,
                "content": cleaned_content,
                "preview": cleaned_content[:50],
                "url": entry.link,
                "subreddit": subreddit,
                "posted_at": entry.published
            }

            all_posts.append(post)

            # Debug print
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
    Fetch posts and return ONLY unseen posts (based on MongoDB)
    """
    seen_posts = load_seen_posts()   # URLs from MongoDB
    all_posts = fetch_posts()
    new_posts = []

    for post in all_posts:
        if post["url"] not in seen_posts:
            new_posts.append(post)
            seen_posts.add(post["url"])  # optional (in-memory optimization)

    # Save new posts into MongoDB
    save_seen_posts(new_posts)

    return new_posts


# ----------------------
# Run standalone (testing)
# ----------------------
if __name__ == "__main__":
    print("🚀 Reddit Monitor Started...")

    new_posts = fetch_new_posts()

    print(f"\n✅ Total new posts fetched: {len(new_posts)}")