
from pydantic import BaseModel, Field, ValidationError, ConfigDict


# Define the expected structure
class ClaimDecision(BaseModel):
    claim_id: str
    approved: bool
    amount_inr: float = Field(ge=0)
    reason: str


# Data received from an LLM
raw = {
    "claim_id": "CLM-8842",
    "approved": "yes",
    "amount_inr": 500,
    "reason": "Policy lapsed before incident date"
}


print("----- LAX MODE -----")

try:
    decision = ClaimDecision(**raw)
    print("Validated data:", decision)
except ValidationError as exc:
    for error in exc.errors():
        print(error["loc"], "->", error["msg"])


# Correct the amount
raw["amount_inr"] = 1200

print("\n----- VALID DATA -----")

try:
    decision = ClaimDecision(**raw)

    print("Claim ID:", decision.claim_id)
    print("Approved:", decision.approved)
    print("Amount:", decision.amount_inr)
    print("Reason:", decision.reason)

    # Convert Pydantic object into a dictionary
    print("Dictionary:", decision.model_dump())

except ValidationError as exc:
    print(exc)


# Strict validation example
class StrictClaimDecision(BaseModel):
    model_config = ConfigDict(strict=True)

    claim_id: str
    approved: bool
    amount_inr: float = Field(ge=0)
    reason: str


print("\n----- STRICT MODE -----")

try:
    strict_decision = StrictClaimDecision(**raw)
    print(strict_decision)
except ValidationError as exc:
    for error in exc.errors():
        print(error["loc"], "->", error["msg"])
