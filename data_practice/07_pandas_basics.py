
import pandas as pd

# Read CSV into a DataFrame
df = pd.read_csv("data_practice/05_claims.csv")

# Display complete data
print("COMPLETE DATA:")
print(df)

# Display first two rows
print("\nFIRST TWO ROWS:")
print(df.head(2))

# Display column names
print("\nCOLUMNS:")
print(df.columns)

# Display basic statistics
print("\nSTATISTICS:")
print(df.describe())

# Filter approved claims
print("\nAPPROVED CLAIMS:")
print(df[df["approved"] == True])
