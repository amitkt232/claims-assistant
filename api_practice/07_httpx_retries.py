
import httpx
import time

url = "https://httpbin.org/status/500"

max_retries = 3

for attempt in range(1, max_retries + 1):

    try:
        print(f"Attempt {attempt}...")

        response = httpx.get(url, timeout=10)

        response.raise_for_status()

        print("Request successful!")
        break

    except httpx.HTTPStatusError as e:

        print("HTTP Error:", e.response.status_code)

        if e.response.status_code == 400:
            print("Bad request. Not retrying.")
            break

        if e.response.status_code not in (429, 500, 502, 503, 504):
            print("Non-retryable HTTP error.")
            break

        if attempt == max_retries:
            print("Maximum retries reached.")
            break

        wait_time = 2 ** (attempt - 1)

        print(f"Retrying after {wait_time} seconds...")
        time.sleep(wait_time)

    except httpx.RequestError as e:

        print("Request error:", e)

        if attempt == max_retries:
            print("Maximum retries reached.")
            break

        wait_time = 2 ** (attempt - 1)

        print(f"Retrying after {wait_time} seconds...")
        time.sleep(wait_time)
