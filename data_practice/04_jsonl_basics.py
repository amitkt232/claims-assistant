
import json

# Open the JSONL file
with open("data_practice/03_claims.jsonl", "r") as file:

    # Read each line separately
    for line in file:
        if not line.strip():
            continue# Skip empty lines
        # Convert JSON string into Python dictionary
        claim = json.loads(line)

        # Display claim details
        print("Claim ID:", claim["claim_id"])
        print("Amount:", claim["amount"])
        print("Approved:", claim["approved"])
        print("-------------------")
