import redis

class RedisUtils:
    def __init__(self, host="127.0.0.1", port=6379, db=0, decode_responses=True):
        self.r = redis.Redis(host=host, port=port, db=db, decode_responses=decode_responses)

    def close(self):
        self.r.connection_pool.disconnect()