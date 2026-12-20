
import pandas as pd

# Claims DataFrame
claims = pd.DataFrame({
    "claim_id": [101, 102, 103, 104],
    "customer_id": [1, 2, 3, 5],
    "amount": [5000, 8000, 3500, 12000]
})

# Customers DataFrame
customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "customer_name": ["Rahul", "Priya", "Amit", "Sneha"]
})

# INNER JOIN
inner_result = pd.merge(
    claims, customers,
    on="customer_id",
    how="inner"
)

print("INNER JOIN:")
print(inner_result)

# LEFT JOIN
left_result = pd.merge(
    claims, customers,
    on="customer_id",
    how="left"
)

print("\nLEFT JOIN:")
print(left_result)

# RIGHT JOIN
right_result = pd.merge(
    claims, customers,
    on="customer_id",
    how="right"
)

print("\nRIGHT JOIN:")
print(right_result)

# OUTER JOIN
outer_result = pd.merge(
    claims, customers,
    on="customer_id",
    how="outer"
)

print("\nOUTER JOIN:")
print(outer_result)
