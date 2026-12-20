
import httpx
import uuid

url = "https://httpbin.org/anything"

# Generate one unique key
idempotency_key = str(uuid.uuid4())

headers = {
    "Idempotency-Key": idempotency_key
}

payload = {
    "prompt": "Explain Generative AI"
}

# First request
response1 = httpx.post(
    url,
    json=payload,
    headers=headers,
    timeout=10
)

print("First Request:")
print("Status:", response1.status_code)
print("Key:", idempotency_key)


# Retry using the SAME key
response2 = httpx.post(
    url,
    json=payload,
    headers=headers,
    timeout=10
)

print("\nRetry Request:")
print("Status:", response2.status_code)
print("Key:", idempotency_key)
