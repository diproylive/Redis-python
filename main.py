
import redis

# Connect to Redis Server (Memurai)
r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

# Check Redis Connection
try:
    if r.ping():
        print("Redis Connected Successfully!")

except redis.ConnectionError:
    print("Redis Connection Failed!")
    exit()

# print
print("Redis Project Running Successfully!")
