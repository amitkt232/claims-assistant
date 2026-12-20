
import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"

# PUT: Send a complete replacement
put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated complete post",
    "userId": 1
}

put_response = httpx.put(url, json=put_data, timeout=10)

print("PUT Status:", put_response.status_code)
print("PUT Response:", put_response.json())


# PATCH: Update only the title
patch_data = {
    "title": "Only Title Changed"
}

patch_response = httpx.patch(url, json=patch_data, timeout=10)

print("\nPATCH Status:", patch_response.status_code)
print("PATCH Response:", patch_response.json())
