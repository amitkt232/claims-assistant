
import json

# Python dictionary
claim = {
    "claim_id": "CLM101",
    "approved": True,
    "amount": 5000,
    "reason": "Valid insurance claim"
}

# Convert Python dictionary into JSON string
json_data = json.dumps(claim, indent=4)

print("JSON DATA:")
print(json_data)

# Convert JSON string back into Python dictionary
python_data = json.loads(json_data)

print("\nCLAIM ID:", python_data["claim_id"])
print("AMOUNT:", python_data["amount"])
