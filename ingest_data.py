import json
from pymongo import MongoClient
from datetime import datetime


client = MongoClient('mongodb://localhost:27017/')
db = client['eurovision_db']
tweets_col = db['tweets']

def get_tweet_type(tweet):
    if 'retweeted_status' in tweet: return 'retweet'
    if 'quoted_status' in tweet: return 'quote'
    if tweet.get('in_reply_to_status_id'): return 'reply'
    return 'simple'


files = [
    'Eurovision3.json', 'Eurovision4.json', 'Eurovision5.json', 
    'Eurovision6.json', 'Eurovision7.json', 'Eurovision8.json', 
    'Eurovision9.json', 'Eurovision10.json'
]

for file_name in files:
    print(f"--- Starting {file_name} ---")
    batch = []
    
    with open(file_name, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line: continue 
            
            try:
                tweet = json.loads(line)
                
                
                tweet['_id'] = tweet.get('id')
                
                
                if 'created_at' in tweet:
                    tweet['created_at_dt'] = datetime.strptime(
                        tweet['created_at'], '%a %b %d %H:%M:%S %z %Y'
                    )
                
                
                tweet['tweet_type'] = get_tweet_type(tweet)
                
                
                if 'entities' in tweet and 'hashtags' in tweet['entities']:
                    for h in tweet['entities']['hashtags']:
                        h['text'] = h['text'].lower()

                batch.append(tweet)
                
              
                if len(batch) >= 1000:
                    try:
                        tweets_col.insert_many(batch, ordered=False)
                    except: pass 
                    batch = []
                    
            except Exception as e:
                continue 


    if batch:
        try:
            tweets_col.insert_many(batch, ordered=False)
        except: pass

print("all data is loaded")
