
import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse


app = FastAPI(
    title="Claims API",
    description="Claims API with streaming support",
    version="1.0.0"
)


# Allow our Next.js frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to Claims API"}


# Normal API endpoint
@app.get("/claims/{claim_id}")
def get_claim(claim_id: int):

    return {
        "claim_id": claim_id,
        "customer_name": "Rahul",
        "amount": 5000,
        "status": "Approved"
    }


# SSE streaming endpoint
@app.get("/stream")
async def stream():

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

    return StreamingResponse(
        generate_response(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )
