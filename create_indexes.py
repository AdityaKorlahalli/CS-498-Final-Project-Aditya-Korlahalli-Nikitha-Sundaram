from pymongo import MongoClient
client = MongoClient('mongodb://localhost:27017/')
db = client['eurovision_db']

print("Building indexes... this may take a few minutes because your data is large.")

# For Query 1 (User threads)
db.tweets.create_index([("user.screen_name", 1), ("created_at_dt", 1)])
# For Query 2 (Country analysis)
db.tweets.create_index("place.country")
# For Query 4 (Hashtag counting)
db.tweets.create_index("entities.hashtags.text")
# For Query 5 & 6 (Verified users and replies)
db.tweets.create_index("user.verified")
db.tweets.create_index("in_reply_to_user_id")

print("Done! Your database is now optimized.")