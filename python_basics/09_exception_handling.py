def process_claim(claim_amount: float) -> str:
    if claim_amount <= 0:
        raise ValueError("Claim amount must be greater than zero")

    return f"Claim of {claim_amount} processed successfully"


try:
    amount = float(input("Enter claim amount: "))

    result = process_claim(amount)

except ValueError as error:
    print("Error:", error)

else:
    print(result)

finally:
    print("Claim processing completed.")