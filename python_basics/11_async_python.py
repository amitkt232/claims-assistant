
import asyncio
import time


# Simulates one LLM API call
async def answer_question(i: int) -> str:
    print(f"Starting request {i}")

    # Simulates waiting for an API response
    await asyncio.sleep(2)

    print(f"Completed request {i}")
    return f"Answer for document {i}"


# Run tasks one after another
async def sequential_execution():
    start = time.perf_counter()

    results = []

    for i in range(1, 4):
        result = await answer_question(i)
        results.append(result)

    elapsed = time.perf_counter() - start

    print("\nSequential results:", results)
    print(f"Sequential time: {elapsed:.2f} seconds")


# Run tasks concurrently
async def concurrent_execution():
    start = time.perf_counter()

    results = await asyncio.gather(
        answer_question(1),
        answer_question(2),
        answer_question(3)
    )

    elapsed = time.perf_counter() - start

    print("\nConcurrent results:", results)
    print(f"Concurrent time: {elapsed:.2f} seconds")


async def main():
    print("===== SEQUENTIAL EXECUTION =====")
    await sequential_execution()

    print("\n===== CONCURRENT EXECUTION =====")
    await concurrent_execution()


asyncio.run(main())
