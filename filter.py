# import re

# # Keywords and common variations
# KEYWORDS = [
#     # Existing
#     r"contract[s]?",
#     r"agreement[s]?",
#     r"\bnda\b",
#     r"non[- ]?disclosure",
#     r"legal review",
#     r"terms and conditions",
#     r"sign(ing)? (a )?document",
#     r"clause[s]?",
#     r"breach",
#     r"liability",
#     r"legal document[s]?",
#     r"binding",
#     r"lawsuit[s]?",
#     r"settlement[s]?",
#     r"attorney",
#     r"legal advice",

#     # 🔥 NEW (very important)
#     r"sue|suing",
#     r"court",
#     r"not paying|unpaid|payment issue",
#     r"invoice dispute",
#     r"scam|fraud",
#     r"small claims",
#     r"client.*not.*pay",
#     r"can i sue",
#     r"legal action",
#     r"breach of contract"
# ]

# # Pre-compile regex for speed
# KEYWORD_REGEX = re.compile("|".join(KEYWORDS), re.IGNORECASE)

# def is_relevant(post):
#     full_text = f"{post['title']} {post['content']}"
#     match = KEYWORD_REGEX.search(full_text)
#     print(f"DEBUG: checking post '{post['title']}' -> match: {bool(match)}")
#     return bool(match)

# def filter_posts(posts):
#     return [post for post in posts if is_relevant(post)]























# filter.py

import re
import json
import requests
import logging

# ----------------------
# Configuration
# ----------------------
OPENROUTER_API_KEY = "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"  # 🔑 Replace with your key
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
FREE_MODEL         = "gpt-4o-mini"  # ✅ Free model on OpenRouter

# ----------------------
# Keyword Filter (fast pre-filter — no API cost)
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
    full_text = f"{post['title']} {post['content']}"
    match = KEYWORD_REGEX.search(full_text)
    print(f"DEBUG keyword: '{post['title']}' -> match: {bool(match)}")
    return bool(match)

# ----------------------
# AI Filter via OpenRouter (semantic check)
# ----------------------
def ai_is_relevant(post):
    """
    Uses OpenRouter free model to semantically decide if a post
    is relevant to legal/contract issues — even if no keywords match.
    """
    prompt = f"""You are a legal content classifier. Decide if this Reddit post is relevant to any of these topics:
- Contracts, agreements, NDAs
- Legal disputes, lawsuits, court
- Non-payment, invoice issues, client disputes
- Freelancer or business legal problems
- Employment disputes, wrongful termination
- Fraud, scams, breach of trust in business

Reddit Post:
Title: {post['title']}
Content: {post['content'][:500]}

Reply with ONLY a valid JSON object, no extra text, no markdown:
{{"relevant": true, "reason": "one line reason"}}
or
{{"relevant": false, "reason": "one line reason"}}"""

    try:
        response = requests.post(
            OPENROUTER_API_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://reddit-monitor.local",  # required by OpenRouter
                "X-Title": "Reddit Legal Monitor"                # optional but recommended
            },
            json={
                "model": FREE_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "max_tokens": 100,
                "temperature": 0  # deterministic output for classification
            },
            timeout=15
        )

        result = response.json()

        # Extract text from OpenRouter response
        raw_text = result["choices"][0]["message"]["content"].strip()

        # Clean markdown fences if model adds them
        raw_text = raw_text.replace("```json", "").replace("```", "").strip()

        parsed = json.loads(raw_text)
        is_relevant = parsed.get("relevant", False)
        reason = parsed.get("reason", "")

        print(f"DEBUG AI: '{post['title']}' -> relevant: {is_relevant} | reason: {reason}")
        return is_relevant

    except requests.exceptions.Timeout:
        logging.warning(f"AI filter timeout for post '{post['title']}'")
        print(f"DEBUG AI: timeout for '{post['title']}' — skipping")
        return False

    except json.JSONDecodeError as e:
        logging.warning(f"AI filter JSON parse error for '{post['title']}': {e}")
        print(f"DEBUG AI: JSON parse error for '{post['title']}' — skipping")
        return False

    except Exception as e:
        logging.warning(f"AI filter failed for post '{post['title']}': {e}")
        print(f"DEBUG AI error for '{post['title']}': {e}")
        return False  # If AI fails, skip the post safely

# ----------------------
# Combined Filter (Keyword first, then AI)
# ----------------------
def is_relevant(post):
    """
    Two-stage filtering:
    Stage 1 — Fast keyword check (free, no API call)
    Stage 2 — If keyword misses, use OpenRouter AI for semantic match
    """
    if keyword_match(post):
        return True  # Keyword matched — no API call needed

    # Keyword missed — ask AI
    return ai_is_relevant(post)

def filter_posts(posts):
    return [post for post in posts if is_relevant(post)]