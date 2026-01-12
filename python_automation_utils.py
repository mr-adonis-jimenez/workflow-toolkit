import os
import time
import logging
from functools import wraps

logging.basicConfig(level=logging.INFO)

def retry(max_retries=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logging.warning(f"Attempt {attempt} failed: {e}")
                    time.sleep(delay)
            raise RuntimeError("Max retries exceeded")
        return wrapper
    return decorator

@retry(max_retries=3)
def fetch_env_var(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise ValueError(f"Missing env var: {key}")
    return value
