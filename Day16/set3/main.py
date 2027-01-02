
import csv
from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean


# ==================================================
# CUSTOM EXCEPTION
# ==================================================

class DataQualityError(Exception):
    """Raised when sales data is incomplete or invalid."""


# ==================================================
# CREATE SAMPLE SALES DATA
# ==================================================

CSV_FILE = Path("sales.csv")

sales_data = [
    ["O101", "Asha", "Electronics", "Laptop", 55000, "2026-01-05", "South", "Chennai"],
    ["O102", "Bala", "Clothing", "Shirt", 1200, "2026-01-10", "South", "Chennai"],
    ["O103", "Charan", "Electronics", "Phone", 25000, "2026-02-12", "North", "Delhi"],
    ["O104", "Asha", "Furniture", "Chair", 5000, "2026-02-15", "South", "Chennai"],
    ["O105", "Divya", "Clothing", "Jeans", 2000, "2026-03-05", "West", "Mumbai"],
    ["O106", "Esha", "Electronics", "Tablet", 18000, "2026-03-10", "West", "Pune"],
    ["O107", "Bala", "Furniture", "Table", 8000, "2026-03-15", "South", "Coimbatore"],
    ["O108", "Charan", "Clothing", "Jacket", 3500, "2026-04-02", "North", "Delhi"],
    ["O109", "Asha", "Electronics", "Monitor", 12000, "2026-04-12", "South", "Chennai"],
    ["O110", "Divya", "Furniture", "Sofa", 30000, "2026-04-20", "West", "Mumbai"],
    ["O111", "Esha", "Clothing", "Dress", 2500, "2026-05-05", "West", "Pune"],
    ["O112", "Bala", "Electronics", "Keyboard", 1500, "2026-05-15", "South", "Coimbatore"],
    ["O113", "Charan", "Furniture", "Bed", 22000, "2026-06-01", "North", "Delhi"],
    ["O114", "Divya", "Electronics", "Camera", 40000, "2026-06-10", "West", "Mumbai"],
    ["O115", "Asha", "Clothing", "Shoes", 3000, "2026-06-20", "South", "Chennai"],
    ["O116", "Esha", "Furniture", "Shelf", 6000, "2026-07-05", "West", "Pune"],
    ["O117", "Bala", "Electronics", "Mouse", 800, "2026-07-15", "South", "Coimbatore"],
    ["O118", "Charan", "Clothing", "T-Shirt", 900, "2026-08-01", "North", "Delhi"],
    ["O119", "Divya", "Electronics", "Speaker", 4500, "2026-08-12", "West", "Mumbai"],
    ["O120", "Asha", "Furniture", "Cupboard", 15000, "2026-09-01", "South", "Chennai"],
    ["O121", "Esha", "Electronics", "Printer", 9000, "2026-09-15", "West", "Pune"],
    ["O122", "Bala", "Clothing", "Cap", 500, "2026-10-05", "South", "Coimbatore"],
    ["O123", "Charan", "Furniture", "Desk", 7000, "2026-10-20", "North", "Delhi"],
    ["O124", "Divya", "Clothing", "Bag", 1800, "2026-11-10", "West", "Mumbai"],
    ["O125", "Asha", "Electronics", "Headphones", 3500, "2026-12-05", "South", "Chennai"],
    ["O126", "Esha", "Furniture", "Cabinet", 11000, "2026-12-15", "West", "Pune"],
    ["O127", "Bala", "Electronics", "Mousepad", "", "2026-12-20", "South", "Coimbatore"],
    ["O128", "Charan", "Clothing", "Socks", 400, "2026-12-25", "North", "Delhi"]
]


with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "order_id", "customer", "category", "product",
        "price", "order_date", "region", "city"
    ])

    writer.writerows(sales_data)


print("Sample sales CSV created.")


# ==================================================
# TASK 1: LOAD AND VALIDATE SALES DATA
# ==================================================

def load_sales(filename):

    valid_records = []
    failed_records = []

    with open(filename, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                if not row["price"]:
                    raise DataQualityError(
                        f"Missing price for order {row['order_id']}"
                    )

                row["price"] = float(row["price"])

                valid_records.append(row)

            except DataQualityError as error:

                failed_records.append(row["order_id"])
                print("DATA QUALITY ERROR:", error)

                # Continue processing the remaining records
                continue

    return valid_records, failed_records


sales, failed_orders = load_sales(CSV_FILE)

print("\nDATA LOADING SUMMARY")
print("Total records:", len(sales) + len(failed_orders))
print("Valid records:", len(sales))
print("Invalid records:", len(failed_orders))


# ==================================================
# TASK 2: SIX ANALYTICS FUNCTIONS
# ==================================================

# 1. Revenue per category

def revenue_per_category(records):

    revenue = defaultdict(float)

    for record in records:
        revenue[record["category"]] += record["price"]

    return dict(revenue)


# 2. Top N customers

def top_n_customers(records, n=3):

    customer_revenue = defaultdict(float)

    for record in records:
        customer_revenue[record["customer"]] += record["price"]

    return sorted(
        customer_revenue.items(),
        key=lambda item: item[1],
        reverse=True
    )[:n]


# 3. Partition high and low value orders

def partition_orders(records, threshold=10000):

    high_value = [
        record for record in records
        if record["price"] >= threshold
    ]

    low_value = [
        record for record in records
        if record["price"] < threshold
    ]

    return high_value, low_value


# 4. Month-wise sales

def month_wise_sales(records):

    monthly_sales = defaultdict(float)

    for record in records:
        month = record["order_date"][:7]
        monthly_sales[month] += record["price"]

    return dict(sorted(monthly_sales.items()))


# 5. Repeat customers

def repeat_customers(records):

    customer_counts = Counter(
        record["customer"] for record in records
    )

    return {
        customer: count
        for customer, count in customer_counts.items()
        if count > 1
    }


# 6. Average basket value

def average_basket(records):

    order_totals = defaultdict(float)

    for record in records:
        order_totals[record["order_id"]] += record["price"]

    return mean(order_totals.values())


# ==================================================
# DISPLAY SIX ANALYTICS RESULTS
# ==================================================

print("\nTASK 1: REVENUE PER CATEGORY")

category_revenue = revenue_per_category(sales)

for category, revenue in category_revenue.items():
    print(category, ":", round(revenue, 2))


print("\nTASK 2: TOP 3 CUSTOMERS")

top_customers = top_n_customers(sales)

for customer, revenue in top_customers:
    print(customer, ":", round(revenue, 2))


print("\nTASK 3: HIGH AND LOW VALUE ORDERS")

high_orders, low_orders = partition_orders(sales)

print("High value orders:", len(high_orders))
print("Low value orders:", len(low_orders))


print("\nTASK 4: MONTH-WISE SALES")

monthly_revenue = month_wise_sales(sales)

for month, revenue in monthly_revenue.items():
    print(month, ":", round(revenue, 2))


print("\nTASK 5: REPEAT CUSTOMERS")

repeat_customer_data = repeat_customers(sales)

for customer, count in repeat_customer_data.items():
    print(customer, ":", count, "orders")


print("\nTASK 6: AVERAGE BASKET VALUE")

average_value = average_basket(sales)

print("Average basket:", round(average_value, 2))


# ==================================================
# TASK 3: statistics.mean AND MULTI-LEVEL GROUPING
# ==================================================

print("\nTASK 3: REGION AND CITY ORDER COUNTS")

region_city_counts = defaultdict(Counter)

for record in sales:
    region_city_counts[record["region"]][record["city"]] += 1


nested_counts = {
    region: {
        city: count
        for city, count in city_counts.items()
    }
    for region, city_counts in region_city_counts.items()
}

for region, cities in nested_counts.items():
    print(region, ":", cities)


print("\nAVERAGE ORDER PRICE PER REGION")

region_prices = defaultdict(list)

for record in sales:
    region_prices[record["region"]].append(record["price"])

region_averages = {
    region: mean(prices)
    for region, prices in region_prices.items()
}

for region, average in region_averages.items():
    print(region, ":", round(average, 2))


# ==================================================
# TASK 4: ITERTOOLS GROUPBY
# ==================================================

print("\nMONTH-WISE GROUPING USING GROUPBY")

sorted_sales = sorted(
    sales,
    key=lambda record: record["order_date"][:7]
)

for month, group in groupby(
    sorted_sales,
    key=lambda record: record["order_date"][:7]
):

    monthly_records = list(group)

    total = sum(
        record["price"] for record in monthly_records
    )

    print(month, ":", round(total, 2))


# ==================================================
# TASK 5: PYTHON VS SQL RECONCILIATION
# ==================================================

print("\nPYTHON VS SQL RECONCILIATION")

reconciliation = {
    "Revenue per category": "SUM(price) GROUP BY category",
    "Top customers": "SUM(price) GROUP BY customer ORDER BY revenue DESC",
    "High value orders": "WHERE price >= 10000",
    "Month-wise sales": "GROUP BY YEAR(order_date), MONTH(order_date)",
    "Repeat customers": "GROUP BY customer HAVING COUNT(*) > 1",
    "Average basket": "AVG(order_total) after grouping by order_id"
}

for result, sql_logic in reconciliation.items():
    print(result)
    print("SQL equivalent:", sql_logic)
    print("Status: Logic equivalent; execute SQL to verify values.")


# ==================================================
# TASK 6: SAVE RECONCILIATION REPORT
# ==================================================

REPORT_FILE = Path("reconciliation_report.txt")

with REPORT_FILE.open("w", encoding="utf-8") as file:

    file.write("SALES ANALYTICS RECONCILIATION REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write("Valid records: " + str(len(sales)) + "\n")
    file.write("Invalid records: " + str(len(failed_orders)) + "\n\n")

    file.write("REVENUE PER CATEGORY\n")

    for category, revenue in category_revenue.items():
        file.write(f"{category}: {revenue:.2f}\n")

    file.write("\nTOP CUSTOMERS\n")

    for customer, revenue in top_customers:
        file.write(f"{customer}: {revenue:.2f}\n")

    file.write("\nMONTH-WISE SALES\n")

    for month, revenue in monthly_revenue.items():
        file.write(f"{month}: {revenue:.2f}\n")

    file.write("\nREPEAT CUSTOMERS\n")

    for customer, count in repeat_customer_data.items():
        file.write(f"{customer}: {count}\n")

    file.write("\nAVERAGE BASKET VALUE\n")
    file.write(f"{average_value:.2f}\n")

    file.write("\nINVALID ORDERS\n")
    file.write(", ".join(failed_orders))


# ==================================================
# FINAL VALIDATION
# ==================================================

assert len(sales) == 27
assert len(failed_orders) == 1
assert len(category_revenue) == 3
assert len(repeat_customer_data) == 5

print("\nAll sales analytics tests completed successfully.")
print("Report created:", REPORT_FILE)
