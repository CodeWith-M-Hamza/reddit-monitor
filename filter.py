
import re
import json
import requests
import logging
from dotenv import load_dotenv
import os

# ✅ Import DB from central module
from mongodb_client import post_collection

load_dotenv()

# ----------------------
# Configuration
# ----------------------
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
FREE_MODEL = "gpt-4o-mini"

# ----------------------
# Keyword Filter
# ----------------------
KEYWORDS = [
    r"contract[s]?", r"agreement[s]?", r"\bnda\b", r"non[- ]?disclosure",
    r"legal review", r"terms and conditions", r"sign(ing)? (a )?document",
    r"clause[s]?", r"breach", r"liability", r"legal document[s]?",
    r"binding", r"lawsuit[s]?", r"settlement[s]?", r"attorney",
    r"legal advice", r"sue|suing", r"court", r"not paying|unpaid|payment issue",
    r"invoice dispute", r"scam|fraud", r"small claims", r"client.*not.*pay",
    r"can i sue", r"legal action", r"breach of contract",
    r"owes me", r"refused to pay", r"ghosted", r"stolen", r"dispute",
    r"fired", r"terminated", r"wrongful", r"employer", r"employee",
    r"freelancer", r"unpaid invoice", r"money owed", r"legal help",
    r"legal issue", r"rights", r"compensation", r"damages"
]

KEYWORD_REGEX = re.compile("|".join(KEYWORDS), re.IGNORECASE)


def keyword_match(post):
    full_text = f"{post.get('title', '')} {post.get('content', '')}"
    match = KEYWORD_REGEX.search(full_text)
    print(f"DEBUG keyword: '{post.get('title', '')}' -> {bool(match)}")
    return bool(match)


# ----------------------
# AI Filter
# ----------------------
def ai_is_relevant(post):
    prompt = f"""Classify if this Reddit post is related to legal/contract issues.

Title: {post.get('title', '')}
Content: {post.get('content', '')[:500]}

Return ONLY JSON:
{{"relevant": true/false, "reason": "short reason"}}"""

    try:
        response = requests.post(
            OPENROUTER_API_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://reddit-monitor.local",
                "X-Title": "Reddit Monitor"
            },
            json={
                "model": FREE_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0,
                "max_tokens": 100
            },
            timeout=15
        )

        result = response.json()
        raw = result["choices"][0]["message"]["content"].strip()

        raw = raw.replace("```json", "").replace("```", "").strip()
        parsed = json.loads(raw)

        return parsed.get("relevant", False), parsed.get("reason", "")

    except Exception as e:
        logging.warning(f"AI error: {e}")
        return False, "error"


# ----------------------
# Combined Logic
# ----------------------
def is_relevant(post):
    # Skip already processed posts
    if post.get("relevant") is True:
        return True, post.get("ai_reason", "cached")

    if keyword_match(post):
        return True, "keyword_match"

    return ai_is_relevant(post)


# ----------------------
# Main Filter Function
# ----------------------
def filter_posts(posts, save_to_db=True):
    filtered = []

    for post in posts:
        relevant, reason = is_relevant(post)

        post["relevant"] = relevant
        post["ai_reason"] = reason

        # ✅ Save to MongoDB (via central module)
        if save_to_db:
            post_collection.update_one(
                {"url": post["url"]},
                {
                    "$set": {
                        "relevant": relevant,
                        "ai_reason": reason
                    }
                },
                upsert=True
            )

        if relevant:
            filtered.append(post)

    print(f"Filtered {len(filtered)} / {len(posts)} relevant posts")

    return filtered


# ----------------------
# Load Unprocessed Posts
# ----------------------
def load_unprocessed_posts():
    return list(post_collection.find({"relevant": {"$exists": False}}))

if __name__ == "__main__":
    unprocessed = load_unprocessed_posts()
    print(f"Loaded {len(unprocessed)} unprocessed posts from DB")
    filter_posts(unprocessed)