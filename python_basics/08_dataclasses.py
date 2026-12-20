
from dataclasses import dataclass


@dataclass
class Claim:
    claim_id: str
    customer_name: str
    amount: float
    approved: bool


# Create an object
claim1 = Claim(
    claim_id="CLM101",
    customer_name="Amit",
    amount=25000.0,
    approved=True
)

# Display object
print(claim1)

# Access individual attributes
print("Claim ID:", claim1.claim_id)
print("Amount:", claim1.amount)
