
import httpx

url = "https://jsonplaceholder.typicode.com/invalid-endpoint"

try:
    response = httpx.get(url, timeout=10)

    print("Status Code:", response.status_code)

    # Raises an exception for HTTP 4xx and 5xx
    response.raise_for_status()

    print(response.json())

except httpx.HTTPStatusError as e:
    print("HTTP Error:", e)

except httpx.RequestError as e:
    print("Network or Request Error:", e)
