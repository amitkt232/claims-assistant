
import pandas as pd

# Create sample claims data
data = {
    "claim_id": [101, 102, 103, 104],
    "customer": ["Rahul", "Priya", "Amit", "Sneha"],
    "amount": [5000, 8000, 3500, 12000],
    "status": ["Approved", "Pending", "Rejected", "Approved"]
}

df = pd.DataFrame(data)

# Save as CSV
df.to_csv("data_practice/claims_sample.csv", index=False)

# Save as Parquet
df.to_parquet("data_practice/claims_sample.parquet", index=False)

# Read Parquet
parquet_df = pd.read_parquet("data_practice/claims_sample.parquet")

print("Parquet Data:")
print(parquet_df)

print("\nData Types:")
print(parquet_df.dtypes)
