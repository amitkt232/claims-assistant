import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def process_claim(claim_id: str, amount: float) -> str:
    logging.info("Processing claim: %s", claim_id)

    if amount <= 0:
        logging.error("Invalid claim amount: %s", amount)
        raise ValueError("Claim amount must be greater than zero")

    logging.info("Claim processed successfully")

    return f"Claim {claim_id} approved for {amount}"


try:
    result = process_claim("CLM101", 5000)
    print(result)

except ValueError:
    logging.exception("Claim processing failed")