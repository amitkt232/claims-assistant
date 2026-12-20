
import json

claim = {
    "claim_id": "CLM102",
    "approved": True,
    "amount": 7500,
    "reason": "Claim approved"
}

# Write Python dictionary into a JSON file
with open("data_practice/claim.json", "w") as file:
    json.dump(claim, file, indent=4)

print("JSON file created successfully!")

# Read data from the JSON file
with open("data_practice/claim.json", "r") as file:
    data = json.load(file)

print("\nData read from JSON file:")
print(data)

print("\nClaim ID:", data["claim_id"])
