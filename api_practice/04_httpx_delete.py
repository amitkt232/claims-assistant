
import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"

response = httpx.delete(url, timeout=10)

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Post deleted successfully!")
else:
    print("Delete failed!")

