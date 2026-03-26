

# # main.py

# import time
# import logging
# from fetcher import fetch_new_posts
# from filter import filter_posts

# # -------------------------------
# # LOGGING CONFIGURATION
# # -------------------------------
# logging.basicConfig(
#     filename="fetcher.log",        # File where logs are stored
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# def run_pipeline():
#     """
#     This function runs ONE complete cycle:
#     Fetch → Show all posts → Filter → Show relevant posts → Log
#     """

#     try:
#         logging.info("🔄 Starting new fetch cycle...")

#         # Step 1: Fetch new posts
#         posts = fetch_new_posts()
#         logging.info(f"Fetched {len(posts)} new posts")

#         # Step 2: Print all fetched posts
#         if posts:
#             print("\n🟢 All fetched posts:")
#             logging.info("All fetched posts:")
#             for post in posts:
#                 message = (
#                     f"Title     : {post['title']}\n"
#                     f"Subreddit : r/{post['subreddit']}\n"
#                     f"URL       : {post['url']}\n"
#                     f"{'-'*50}"
#                 )
#                 print(message)
#                 logging.info(message)
#         else:
#             print("\nNo new posts fetched this cycle.")
#             logging.info("No new posts fetched this cycle.")

#         # Step 3: Filter relevant posts
#         relevant_posts = filter_posts(posts)
#         logging.info(f"Filtered {len(relevant_posts)} relevant posts")

#         # Step 4: Print only relevant posts
#         if relevant_posts:
#             print("\n🔹 Relevant posts:")
#             logging.info("Relevant posts:")
#             for post in relevant_posts:
#                 message = (
#                     f"Title     : {post['title']}\n"
#                     f"Subreddit : r/{post['subreddit']}\n"
#                     f"URL       : {post['url']}\n"
#                     f"{'-'*50}"
#                 )
#                 print(message)
#                 logging.info(message)
#         else:
#             print("\nNo relevant posts found.")
#             logging.info("No relevant posts found.")

#     except Exception as e:
#         logging.error(f"Error occurred: {str(e)}")
#         print(f"Error occurred: {str(e)}")


# # -------------------------------
# # LOOP (REAL-TIME STYLE)
# # -------------------------------
# if __name__ == "__main__":
#     print("🚀 Reddit Monitor Started...\n")

#     while True:
#         run_pipeline()
#         print("\n⏳ Waiting 60 seconds...\n")
#         time.sleep(60)  # change as needed















# main.py

import time
import logging
from fetcher import fetch_new_posts
from filter import filter_posts
from notifier import send_email

# -------------------------------
# LOGGING CONFIGURATION
# -------------------------------
logging.basicConfig(
    filename="fetcher.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    """
    Runs ONE complete cycle:
    Fetch → Show all posts → Filter → Show relevant posts → Notify → Log
    """

    try:
        logging.info("🔄 Starting new fetch cycle...")

        # Step 1: Fetch new posts
        posts = fetch_new_posts()
        logging.info(f"Fetched {len(posts)} new posts")

        # Step 2: Print all fetched posts
        if posts:
            print("\n🟢 All fetched posts:")
            logging.info("All fetched posts:")
            for post in posts:
                message = (
                    f"Title     : {post['title']}\n"
                    f"Subreddit : r/{post['subreddit']}\n"
                    f"URL       : {post['url']}\n"
                    f"{'-'*50}"
                )
                print(message)
                logging.info(message)
        else:
            print("\nNo new posts fetched this cycle.")
            logging.info("No new posts fetched this cycle.")

        # Step 3: Filter relevant posts
        relevant_posts = filter_posts(posts)
        logging.info(f"Filtered {len(relevant_posts)} relevant posts")

        # Step 4: Print only relevant posts
        if relevant_posts:
            print("\n🔹 Relevant posts:")
            logging.info("Relevant posts:")
            for post in relevant_posts:
                message = (
                    f"Title     : {post['title']}\n"
                    f"Subreddit : r/{post['subreddit']}\n"
                    f"URL       : {post['url']}\n"
                    f"{'-'*50}"
                )
                print(message)
                logging.info(message)
        else:
            print("\nNo relevant posts found.")
            logging.info("No relevant posts found.")

        # Step 5: Send email notification for relevant posts
        if relevant_posts:
            print("\n📧 Sending email notification...")
            logging.info("Sending email notification...")
            send_email(relevant_posts)
        else:
            print("\n📭 No email sent — no relevant posts this cycle.")
            logging.info("No email sent — no relevant posts this cycle.")

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        print(f"Error occurred: {str(e)}")


# -------------------------------
# LOOP (REAL-TIME STYLE)
# -------------------------------
if __name__ == "__main__":
    print("🚀 Reddit Monitor Started...\n")

    while True:
        run_pipeline()
        print("\n⏳ Waiting 60 seconds...\n")
        time.sleep(60)