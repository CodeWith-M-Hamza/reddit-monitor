from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from urllib.parse import quote_plus
from dotenv import load_dotenv
import os 
# Replace these with your actual credentials
# username = quote_plus("hamzasattar5003")
# password = quote_plus("Hamza@5003")  # Replace YOUR_PASSWORD_HERE with your actual password
load_dotenv()
# Connection URI
username=os.getenv("MONGODB_USERNAME")
password=os.getenv("MONGODB_PASSWORD")
password=quote_plus(password)
uri = f"mongodb+srv://{username}:{password}@cluster0.hnuid.mongodb.net/?appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
db=client['reddit_monitor']
post_collection=db['posts']
filtered_collection=db['filtered_posts']
# Send a ping to confirm a successful connection
# try:
#     client.admin.command('ping')
#     print("Pinged your deployment. You successfully connected to MongoDB!")
# except Exception as e:
#     print("Error connecting to MongoDB:", e)

# if __name__ == "__main__":
#     print("MongoDB connection test completed.")