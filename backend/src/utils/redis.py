import redis

from src.utils.config import settings

# Connect to Redis (default host=localhost, port=6379)
r = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=0, decode_responses=True)

# Test connection
def init_redis():
    try:
        r.ping()
        print("Connected to Redis!")
    except redis.ConnectionError:
        print("Failed to connect to Redis")