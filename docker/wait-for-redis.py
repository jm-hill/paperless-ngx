#!/usr/bin/env python3
"""Simple script which attempts to ping the Redis broker as set in the
environment for a certain number of times, waiting a little bit in between """
import os
import sys
import time
from typing import Final

from redis import Redis

if __name__ == "__main__":

    MAX_RETRY_COUNT: Final[int] = 5
    RETRY_SLEEP_SECONDS: Final[int] = 5

    # Set Redis host, port, user, and password from environment, including
    # default values.
    redis_host = os.getenv("REDIS_HOST", "localhost")
    redis_port = os.getenv("REDIS_PORT", "6379")
    redis_user = os.getenv("REDIS_USER", "")
    redis_password = os.getenv("REDIS_PASSWORD", "")

    # Create REDIS_URL
    REDIS_URL = f"redis://{redis_user}:{redis_password}@{redis_host}:{redis_port}"

    print(f"Waiting for Redis: {REDIS_URL}", flush=True)

    # Ping Redis
    for retry_count in range(MAX_RETRY_COUNT):
        try:
            redis = Redis.from_url(REDIS_URL)
            redis.ping()
            print(f"Redis is up: {REDIS_URL}", flush=True)
            sys.exit(0)
        except Exception as e:
            print(f"Unable to connect to Redis: {REDIS_URL}", flush=True)
            print(f"Exception: {e}", flush=True)
            time.sleep(RETRY_SLEEP_SECONDS)
