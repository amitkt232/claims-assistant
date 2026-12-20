
import pandas as pd

data = {
    "claim_id": [101, 102, 103, 103, 104],
    "customer": ["Rahul", "Priya", None, None, "Sneha"],
    "amount": [5000, None, 3500, 3500, -200],
    "status": ["Approved", "Pending", "Rejected", "Rejected", "Approved"]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing customer names
df["customer"] = df["customer"].fillna("Unknown")

# Fill missing amounts with 0
df["amount"] = df["amount"].fillna(0)

# Remove invalid negative amounts
df = df[df["amount"] >= 0]

print("\nCleaned Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)
