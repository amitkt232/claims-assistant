
import httpx

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "Learning GenAI",
    "body": "Practicing HTTP POST using httpx",
    "userId": 1
}

response = httpx.post(url, json=new_post, timeout=10)

print("Status Code:", response.status_code)
print("Created Post:")
print(response.json())
