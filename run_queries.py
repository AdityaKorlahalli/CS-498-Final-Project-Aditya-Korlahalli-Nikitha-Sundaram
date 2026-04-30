from pymongo import MongoClient

# Connect to the database
client = MongoClient('mongodb://localhost:27017/')
db = client['eurovision_db']
tweets_col = db['tweets']

def run_analysis():
# --- Query 1: User Thread ---
    target_handle = "blcklcfr"
    print(f"\n{'='*60}")
    print(f" THREAD HISTORY: @{target_handle}")
    print(f"{'='*60}")
    
    query1_results = tweets_col.find(
        {"user.screen_name": target_handle},
        {
            "text": 1, 
            "created_at_dt": 1, # Use the DT field we made for better formatting
            "_id": 1, 
            "in_reply_to_status_id": 1, 
        }
    ).sort("created_at_dt", 1)

    found_any = False
    for i, t in enumerate(query1_results):
        found_any = True
        
        # 1. Format the time to be readable (e.g., 03:58 PM)
        clean_time = t['created_at_dt'].strftime('%I:%M %p')
        
        # 2. Draw a connector if it's not the first tweet
        if i > 0:
            print(f"{' '*8}|")
            print(f"{' '*8}v")

        # 3. Print the Tweet Box
        print(f"[{clean_time}]  ID: {t['_id']}")
        # Indent the text to make it look clean
        wrapped_text = t['text'].replace('\n', ' ')
        print(f"CONTENT: {wrapped_text}")
        
        if t.get('in_reply_to_status_id'):
            print(f"REPLY TO: {t['in_reply_to_status_id']}")
            
    if not found_any:
        print(f"No tweets found for user @{target_handle}.")
    print(f"{'='*60}\n")


    # --- Query 2: Which country is loudest? ---
    print("\n--- Query 2: Top 5 Most Active Countries ---")
    pipeline_q2 = [
        {"$match": {"place.country": {"$ne": None}}},
        {"$group": {"_id": "$place.country", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ]
    for res in tweets_col.aggregate(pipeline_q2):
        print(f"{res['_id']}: {res['count']} tweets")


    # --- Query 4: Top 10 Hashtags (Normalized) ---
    print("\n--- Query 4: Top 10 Hashtags ---")
    pipeline_q4 = [
        {"$unwind": "$entities.hashtags"},
        {"$group": {"_id": "$entities.hashtags.text", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    for tag in tweets_col.aggregate(pipeline_q4):
        print(f"#{tag['_id']}: {tag['count']} uses")

# Start the process
if __name__ == "__main__":
    run_analysis()