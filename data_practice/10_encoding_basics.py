
# Text containing English, Hindi and special characters
text = "Claim approved – भुगतान सफल ₹5000"

# Write using UTF-8 encoding
with open(
    "data_practice/claim_text.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(text)

print("File written successfully!")

# Read using UTF-8 encoding
with open(
    "data_practice/claim_text.txt",
    "r",
    encoding="utf-8"
) as file:
    content = file.read()

print("File content:")
print(content)
