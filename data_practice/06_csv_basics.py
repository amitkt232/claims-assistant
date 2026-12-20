import csv

# Open CSV file
with open("data_practice/05_claims.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    # Read each row as a dictionary
    for claim in reader:
        print("Claim ID:", claim["claim_id"])
        print("Amount:", claim["amount"])
        print("Approved:", claim["approved"])
        print("-------------------")
