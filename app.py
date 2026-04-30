from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['eurovision_db']
tweets_col = db['tweets']

@app.route('/')
def index():
    # 1. Query 2: Top Countries
    pipeline_q2 = [
        {"$match": {"place.country": {"$ne": None}}},
        {"$group": {"_id": "$place.country", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ]
    countries = list(tweets_col.aggregate(pipeline_q2))

    # 2. Query 4: Top Hashtags
    pipeline_q4 = [
        {"$unwind": "$entities.hashtags"},
        {"$group": {"_id": "$entities.hashtags.text", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    hashtags = list(tweets_col.aggregate(pipeline_q4))

    # 3. Query 1: User Thread (Only if searched)
    target_handle = request.args.get('handle')
    thread = []
    if target_handle:
        thread = list(tweets_col.find(
            {"user.screen_name": target_handle},
            {"text": 1, "created_at_dt": 1, "_id": 1}
        ).sort("created_at_dt", 1))

    return render_template('index.html', 
                           countries=countries, 
                           hashtags=hashtags, 
                           thread=thread,
                           handle=target_handle)

if __name__ == '__main__':
    app.run(debug=True)