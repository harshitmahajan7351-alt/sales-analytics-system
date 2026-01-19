import os

def generate_sales_report(cleaned_data):
    total_revenue = 0
    total_transactions = len(cleaned_data)

    product_sales = {}
    region_sales = {}

    for row in cleaned_data:
        revenue = row["Quantity"] * row["UnitPrice"]
        total_revenue += revenue

        product = row["ProductName"]
        region = row["Region"]

        # Product wise revenue
        if product not in product_sales:
            product_sales[product] = 0
        product_sales[product] += revenue

        # Region wise revenue
        if region not in region_sales:
            region_sales[region] = 0
        region_sales[region] += revenue

    # Find top product
    top_product = None
    top_product_revenue = 0
    for product, revenue in product_sales.items():
        if revenue > top_product_revenue:
            top_product_revenue = revenue
            top_product = product

    # Create report text
    report_lines = []
    report_lines.append("================ SALES REPORT ================\n")
    report_lines.append(f"Total Transactions: {total_transactions}\n")
    report_lines.append(f"Total Revenue: {total_revenue:.2f}\n\n")

    report_lines.append("--- Region Wise Sales ---\n")
    for region, revenue in region_sales.items():
        report_lines.append(f"{region}: {revenue:.2f}\n")

    report_lines.append("\n--- Top Selling Product ---\n")
    report_lines.append(f"{top_product} : {top_product_revenue:.2f}\n")
    report_lines.append("=============================================\n")

    # Print report on screen
    print("\n".join([line.strip("\n") for line in report_lines]))

    return "".join(report_lines)


def save_sales_report(report_text, output_file):
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(report_text)

    print(f"\n✅ Sales report saved successfully in: {output_file}")
from collections import defaultdict

def calculate_sales_metrics(valid_transactions):
    """
    Returns:
    total_revenue, product_revenue, region_revenue, daily_revenue
    """

    total_revenue = 0
    product_revenue = defaultdict(float)
    region_revenue = defaultdict(float)
    daily_revenue = defaultdict(float)

    for t in valid_transactions:
        revenue = t["Quantity"] * t["UnitPrice"]
        total_revenue += revenue

        product_revenue[t["ProductName"]] += revenue
        region_revenue[t["Region"]] += revenue
        daily_revenue[t["Date"]] += revenue

    return total_revenue, dict(product_revenue), dict(region_revenue), dict(daily_revenue)


def get_top_product(product_revenue):
    """
    Returns: top product name and revenue
    """
    top_product = None
    top_value = 0

    for product, revenue in product_revenue.items():
        if revenue > top_value:
            top_value = revenue
            top_product = product

    return top_product, top_value
import os

def generate_comprehensive_report(summary, total_revenue, top_product, top_value, region_revenue, output_file):
    """
    Saves a complete report in a text file
    """

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=========== SALES ANALYTICS REPORT ===========\n\n")

        f.write("----- CLEANING SUMMARY -----\n")
        f.write(f"Total records parsed: {summary['total_records']}\n")
        f.write(f"Invalid records removed: {summary['invalid_records']}\n")
        f.write(f"Valid records after cleaning: {summary['valid_records']}\n\n")

        f.write("----- SALES SUMMARY -----\n")
        f.write(f"Total Revenue: {total_revenue:.2f}\n")
        f.write(f"Top Product: {top_product} ({top_value:.2f})\n\n")

        f.write("----- REGION WISE REVENUE -----\n")
        for region, revenue in region_revenue.items():
            f.write(f"{region}: {revenue:.2f}\n")

        f.write("\n=============================================\n")

    print(f"\n✅ Comprehensive report saved in: {output_file}")
