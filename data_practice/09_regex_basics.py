
import re

text = """
Claim ID: CLM101
Policy ID: POL2025
Customer Email: amit@example.com
Claim ID: CLM102
"""

# 1. Find all claim IDs
claim_ids = re.findall(r"CLM\d+", text)
print("Claim IDs:", claim_ids)

# 2. Find all policy IDs
policy_ids = re.findall(r"POL\d+", text)
print("Policy IDs:", policy_ids)

# 3. Find email address
email = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print("Email:", email)

# 4. Replace claim IDs
updated_text = re.sub(r"CLM\d+", "CLAIM_REDACTED", text)
print("\nUpdated Text:")
print(updated_text)
