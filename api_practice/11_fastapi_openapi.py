from fastapi import FastAPI

app = FastAPI(
    title="Claims API",
    description="My first API documentation",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to Claims API"}


@app.get("/claims/{claim_id}")
def get_claim(claim_id: int):
    return {
        "claim_id": claim_id,
        "status": "Approved"
    }
