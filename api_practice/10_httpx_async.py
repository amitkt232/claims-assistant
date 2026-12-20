import asyncio
import httpx
import time


async def fetch_post(client, post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    response = await client.get(url, timeout=10)

    response.raise_for_status()

    data = response.json()

    print(f"Post {post_id}: {data['title']}")


async def main():

    start = time.perf_counter()

    async with httpx.AsyncClient() as client:

        await asyncio.gather(
            fetch_post(client, 1),
            fetch_post(client, 2),
            fetch_post(client, 3)
        )

    end = time.perf_counter()

    print(f"\nTotal time: {end - start:.2f} seconds")


asyncio.run(main())
