import csv
from redisutils import RedisUtils

FOLLOWS_CSV = "follows.csv"  
ru = RedisUtils()
r = ru.r


with open(FOLLOWS_CSV, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    pipe = r.pipeline()
    n = 0

    for row in reader:
        follower = int(row["USER_ID"])
        followee = int(row["FOLLOWS_ID"])

        pipe.sadd(f"followees:{follower}", followee)
        pipe.sadd(f"followers:{followee}", follower)

        n += 1
        if n % 10000 == 0:
            pipe.execute()
            pipe = r.pipeline()

    pipe.execute()

print(f"Loaded {n} follow edges into Redis.")
ru.close()
