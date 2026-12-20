
import httpx

url = "https://httpbin.org/delay/3"

try:
    print("Sending API request...")

    response = httpx.get(url, timeout=1)

    print("Status Code:", response.status_code)
    print(response.json())

except httpx.TimeoutException:
    print("Request timed out!")

except httpx.RequestError as e:
    print("Request failed:", e)
