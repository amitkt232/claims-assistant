
import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"

response = httpx.get(url, timeout=10)

print("Status Code:", response.status_code)

print("Response JSON:")
print(response.json())
