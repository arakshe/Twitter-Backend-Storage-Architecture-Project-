import csv, time
from dbutils import DBUtils
from twitter_api import TwitterAPI

TWEET_CSV = "tweet.csv"

db = DBUtils(user="root", password="password", database="twitter")
api = TwitterAPI(db)

count = 0
t0 = time.perf_counter()

with open(TWEET_CSV, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        user_id = int(row["USER_ID"])
        text = row["TWEET_TEXT"]
        api.postTweet(user_id, text)
        count += 1

elapsed = time.perf_counter() - t0
print(f"postTweet: {count/elapsed:.1f} calls/sec ({count} tweets in {elapsed:.2f}s)")
db.close()
