
import random

max_retries = 3

for attempt in range(1, max_retries + 1):

    base_delay = 2 ** (attempt - 1)

    jitter = random.uniform(0, 1)

    wait_time = base_delay + jitter

    print(f"Attempt: {attempt}")
    print(f"Base delay: {base_delay} seconds")
    print(f"Random jitter: {jitter:.2f} seconds")
    print(f"Total wait: {wait_time:.2f} seconds")
    print("-" * 30)
