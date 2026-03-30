# app.py

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from bson import ObjectId
from fetcher import fetch_new_posts
from filter import filter_posts
from notifier import send_email
from mongodb_client import post_collection
from main import run_pipeline
import logging
from fastapi.middleware.cors import CORSMiddleware
# -------------------------------
# FastAPI app
# -------------------------------
app = FastAPI(title="Reddit Legal Monitor API")

# -------------------------------
# Helper for ObjectId serialization
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # your React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

# -------------------------------
# Routes
# -------------------------------

@app.get("/")
def root():
    return {"message": "🚀 Reddit Legal Monitor API is running. Use /posts or /notify endpoints."}


@app.get("/posts/all")
def get_all_posts():
    """
    Returns all posts stored in MongoDB.
    """
    try:
        posts = list(post_collection.find({}))
        # Convert ObjectId to str
        for post in posts:
            post["_id"] = str(post["_id"])
        return posts
    except Exception as e:
        logging.error(f"Error fetching all posts: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching posts")


@app.get("/posts/relevant")
def get_relevant_posts():
    """
    Returns only posts that are relevant (already filtered in DB).
    """
    try:
        posts = list(post_collection.find({"relevant": True}))
        for post in posts:
            post["_id"] = str(post["_id"])
        return posts
    except Exception as e:
        logging.error(f"Error fetching relevant posts: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching relevant posts")
from threading import Thread
import time

def background_fetch():
    while True:
        run_pipeline()
        time.sleep(60)

Thread(target=background_fetch, daemon=True).start()

@app.post("/pipeline/run")
# def run_pipeline_once():
#     try:
#         result = run_pipeline()  # call main.py logic
#         return result
#     except Exception as e:
#         logging.error(f"Error running pipeline: {str(e)}")
#         raise HTTPException(status_code=500, detail=f"Error running pipeline: {str(e)}")
def run_pipeline_once():
    """
    Fetch → Filter → Save → Notify → Return relevant posts
    """
    new_posts = fetch_new_posts()
    relevant_posts = filter_posts(new_posts)

    for post in new_posts:
        post["relevant"] = post in relevant_posts
        post_collection.update_one(
            {"url": post["url"]},
            {"$setOnInsert": post},
            upsert=True
        )

    if relevant_posts:
        send_email(relevant_posts)

    # Convert ObjectId to str for JSON
    response_posts = []
    for post in relevant_posts:
        post_copy = post.copy()
        if "_id" in post_copy:
            post_copy["_id"] = str(post_copy["_id"])
        response_posts.append(post_copy)

    return {
        "new_posts": len(new_posts),
        "relevant_posts": len(relevant_posts),
        "details": response_posts
    }

@app.get("/notify")
def send_email_now():
    """
    Sends email for relevant posts in DB (already filtered).
    """
    try:
        posts = list(post_collection.find({"relevant": True}))
        for post in posts:
            post["_id"] = str(post["_id"])

        if not posts:
            return {"message": "No relevant posts to notify."}

        send_email(posts)
        return {"message": f"✅ Email sent for {len(posts)} relevant post(s)."}

    except Exception as e:
        logging.error(f"Error sending email: {str(e)}")
        raise HTTPException(status_code=500, detail="Error sending email")