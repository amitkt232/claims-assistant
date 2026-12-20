
import pandas as pd

df = pd.read_csv("data_practice/05_claims.csv")

# 1. Filter claims above 4000
print("CLAIMS ABOVE 4000:")
print(df[df["amount"] > 4000])

# 2. Group by approval status
print("\nGROUP BY APPROVAL:")
print(df.groupby("approved")["amount"].sum())

# 3. Sort by amount (highest first)
print("\nSORTED CLAIMS:")
print(df.sort_values("amount", ascending=False))

# 4. Select specific columns
print("\nSELECTED COLUMNS:")
print(df[["claim_id", "amount"]])
