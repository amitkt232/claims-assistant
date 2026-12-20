
import asyncio

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()


async def generate_response():

    words = [
        "Retrieval",
        "Augmented",
        "Generation",
        "combines",
        "LLMs",
        "with",
        "external",
        "knowledge."
    ]

    for word in words:

        yield f"data: {word}\n\n"

        await asyncio.sleep(0.5)


@app.get("/stream")
async def stream():

    return StreamingResponse(
        generate_response(),
        media_type="text/event-stream"
    )
