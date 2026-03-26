# notifier.py

import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os 

load_dotenv()

# i just want to add sender mail and password and receiver mail in .env file and import overhere

# ----------------------
# Configuration
# ----------------------
SENDER_EMAIL    = os.getenv("SENDER_EMAIL")       # Your Gmail address
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")     # Gmail App Password (NOT your real password)
RECEIVER_EMAIL  = os.getenv("RECEIVER_EMAIL")     # Who

SMTP_SERVER     = "smtp.gmail.com"
SMTP_PORT       = 587

# ----------------------
# Build HTML Email Body
# ----------------------
def build_email_body(posts):
    """
    Builds a clean HTML email body listing all relevant posts.
    """
    rows = ""
    for post in posts:
        rows += f"""
        <tr>
            <td style="padding:10px; border:1px solid #ddd;">
                <a href="{post['url']}" style="color:#1a73e8; text-decoration:none; font-weight:bold;">
                    {post['title']}
                </a>
            </td>
            <td style="padding:10px; border:1px solid #ddd; color:#555;">
                r/{post['subreddit']}
            </td>
            <td style="padding:10px; border:1px solid #ddd; color:#555; font-size:12px;">
                {post.get('posted_at', 'N/A')}
            </td>
        </tr>
        """

    html = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color:#f9f9f9; padding:20px;">
        <div style="max-width:700px; margin:auto; background:#fff; border-radius:8px;
                    padding:24px; box-shadow:0 2px 8px rgba(0,0,0,0.1);">

            <h2 style="color:#1a73e8;">🔔 Reddit Legal Alert</h2>
            <p style="color:#444;">
                <strong>{len(posts)}</strong> new relevant post(s) were found matching your keywords.
            </p>

            <table style="width:100%; border-collapse:collapse; margin-top:16px;">
                <thead>
                    <tr style="background-color:#1a73e8; color:#fff;">
                        <th style="padding:10px; text-align:left;">Post Title</th>
                        <th style="padding:10px; text-align:left;">Subreddit</th>
                        <th style="padding:10px; text-align:left;">Posted At</th>
                    </tr>
                </thead>
                <tbody>
                    {rows}
                </tbody>
            </table>

            <p style="color:#888; font-size:12px; margin-top:24px;">
                This alert was sent automatically by your Reddit Monitor bot.
            </p>
        </div>
    </body>
    </html>
    """
    return html

# ----------------------
# Send Email
# ----------------------
def send_email(posts):
    """
    Sends an HTML email notification listing all relevant posts.
    Call this from main.py after filtering.
    """
    if not posts:
        logging.info("No relevant posts to notify about. Skipping email.")
        return

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"🔔 Reddit Alert: {len(posts)} Relevant Post(s) Found"
        msg["From"]    = SENDER_EMAIL
        msg["To"]      = RECEIVER_EMAIL

        html_body = build_email_body(posts)
        msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())

        logging.info(f"✅ Email sent successfully with {len(posts)} relevant post(s).")
        print(f"✅ Email notification sent! ({len(posts)} post(s))")

    except smtplib.SMTPAuthenticationError:
        logging.error("❌ SMTP Authentication failed. Check your email/app password.")
        print("❌ Email failed: Authentication error. Check SENDER_EMAIL and SENDER_PASSWORD.")

    except smtplib.SMTPException as e:
        logging.error(f"❌ SMTP error occurred: {str(e)}")
        print(f"❌ Email failed: {str(e)}")

    except Exception as e:
        logging.error(f"❌ Unexpected error in send_email: {str(e)}")
        print(f"❌ Unexpected email error: {str(e)}")



# if __name__ == "__main__":
#     test_posts = [
#         {
#             "title": "Test: Can I sue my client for not paying?",
#             "subreddit": "freelance",
#             "url": "https://reddit.com/test",
#             "posted_at": "2025-01-01"
#         }
#     ]
#     send_email(test_posts)