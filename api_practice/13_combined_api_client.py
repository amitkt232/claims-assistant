
import asyncio
import httpx


async def fetch_post(client, post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        response = await client.get(url, timeout=10)

        response.raise_for_status()

        return response.json()

    except httpx.TimeoutException:
        print(f"Post {post_id}: Request timed out")

    except httpx.HTTPStatusError as e:
        print(f"Post {post_id}: HTTP error {e.response.status_code}")

    except httpx.RequestError as e:
        print(f"Post {post_id}: Request failed - {e}")

    return None


async def main():

    async with httpx.AsyncClient() as client:

        results = await asyncio.gather(
            fetch_post(client, 1),
            fetch_post(client, 2),
            fetch_post(client, 3)
        )

        for post in results:

            if post:
                print("\nTitle:", post["title"])
                print("Body:", post["body"])


asyncio.run(main())
