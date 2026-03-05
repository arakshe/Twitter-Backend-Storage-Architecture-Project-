import random, time
from redisutils import RedisUtils
from twitter_api_redis import TwitterAPI

ru = RedisUtils()
r = ru.r
api = TwitterAPI(ru)

timeline_keys = r.keys("timeline:*")
users = [int(k.split(":")[1]) for k in timeline_keys]
if not users:
    users = [1]

num_calls = 5000
t0 = time.perf_counter()

empty = 0
for _ in range(num_calls):
    uid = random.choice(users)
    tl = api.getHomeTimeline(uid, limit=10)
    if len(tl) == 0:
        empty += 1

elapsed = time.perf_counter() - t0
print(f"getHomeTimeline: {num_calls/elapsed:.2f} calls/sec ({num_calls} calls in {elapsed:.2f}s)")
print(f"empty timelines: {empty} ({100*empty/num_calls:.1f}%)")

ru.close()
