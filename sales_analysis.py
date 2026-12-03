import csv
from collections import defaultdict
from decimal import Decimal


daily_sales = defaultdict(Decimal)
payment_collections = defaultdict(Decimal)
product_sales = defaultdict(Decimal)

with open("Online Sales Data.csv", "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:

        
        date = row["Date"]
        product = row["Product Name"]
        payment_method = row["Payment Method"]

        
        revenue = Decimal(row["Total Revenue"])

       
        daily_sales[date] += revenue

        
        payment_collections[payment_method] += revenue

        
        product_sales[product] += revenue



print("\n========== DAILY SALES ==========")

for date, amount in sorted(daily_sales.items()):
    print(f"{date}: ${amount:,.2f}")

print("\n====== PAYMENT COLLECTIONS ======")

for method, amount in sorted(payment_collections.items()):
    print(f"{method}: ${amount:,.2f}")

print("\n========== TOP 10 PRODUCTS ==========")

top_products = sorted(
    product_sales.items(),
    key=lambda item: item[1],
    reverse=True
)[:10]

for rank, (product, amount) in enumerate(top_products, start=1):
    print(f"{rank}. {product}: ${amount:,.2f}")

total_revenue = sum(daily_sales.values())

print("\n========== TOTAL REVENUE ==========")
print(f"Total Revenue: ${total_revenue:,.2f}")

#sales first task