
import csv
from collections import defaultdict
from decimal import Decimal

# Dictionaries to store sales totals
daily_sales = defaultdict(Decimal)
payment_collections = defaultdict(Decimal)
product_sales = defaultdict(Decimal)

# Read the Kaggle CSV file
with open("Online Sales Data.csv", "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Extract data from each row
        date = row["Date"]
        product = row["Product Name"]
        payment_method = row["Payment Method"]

        # Convert revenue into a number
        revenue = Decimal(row["Total Revenue"])

        # Calculate daily sales
        daily_sales[date] += revenue

        # Calculate collections by payment method
        payment_collections[payment_method] += revenue

        # Calculate revenue for each product
        product_sales[product] += revenue


# 1. Display daily sales
print("\n========== DAILY SALES ==========")

for date, amount in sorted(daily_sales.items()):
    print(f"{date}: ${amount:,.2f}")


# 2. Display payment collections
print("\n====== PAYMENT COLLECTIONS ======")

for method, amount in sorted(payment_collections.items()):
    print(f"{method}: ${amount:,.2f}")


# 3. Display top 10 products
print("\n========== TOP 10 PRODUCTS ==========")

top_products = sorted(
    product_sales.items(),
    key=lambda item: item[1],
    reverse=True
)[:10]

for rank, (product, amount) in enumerate(top_products, start=1):
    print(f"{rank}. {product}: ${amount:,.2f}")


# 4. Display overall revenue
total_revenue = sum(daily_sales.values())

print("\n========== TOTAL REVENUE ==========")
print(f"Total Revenue: ${total_revenue:,.2f}")
