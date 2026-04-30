from pymongo import MongoClient
client = MongoClient('mongodb://localhost:27017/')
db = client['eurovision_db']

print("start building indexes")


db.tweets.create_index([("user.screen_name", 1), ("created_at_dt", 1)])

db.tweets.create_index("place.country")

db.tweets.create_index("entities.hashtags.text")

db.tweets.create_index("user.verified")
db.tweets.create_index("in_reply_to_user_id")

print("finished")
