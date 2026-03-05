import random
import time
from dbutils import DBUtils
from twitter_api import TwitterAPI

db = DBUtils(user="root", password="password", database="twitter")
api = TwitterAPI(db)

# pick users that actually have followees (best chance of non-empty timelines)
users = [r[0] for r in db.select("SELECT DISTINCT follower_id FROM FOLLOWS LIMIT 50000;")]

num_calls = 5000
t0 = time.perf_counter()

empty = 0
for _ in range(num_calls):
    uid = random.choice(users)
    timeline = api.getHomeTimeline(uid, limit=10)
    if len(timeline) == 0:
        empty += 1

elapsed = time.perf_counter() - t0
print(f"getHomeTimeline: {num_calls/elapsed:.1f} calls/sec ({num_calls} calls in {elapsed:.2f}s)")
print(f"empty timelines: {empty} ({100*empty/num_calls:.1f}%)")

db.close()
