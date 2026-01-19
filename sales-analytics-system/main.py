from utils.file_handler import read_sales_data
from utils.data_processor import parse_transactions, validate_and_filter, enrich_sales_data
from utils.analytics import calculate_sales_metrics, get_top_product, generate_comprehensive_report
from utils.file_handler import save_cleaned_data
from utils.api_handler import fetch_all_products, create_product_mapping


def main():
    print("\n=========== SALES ANALYTICS SYSTEM ===========\n")

    file_path = "data/sales_data.txt"

    # Step 1: Read file
    print("[1] Reading sales data file...")
    lines = read_sales_data(file_path)

    # Step 2: Parse and clean
    print("[2] Parsing and cleaning data...")
    transactions = parse_transactions(lines)

    # Step 3: Validate and filter
    print("[3] Validating and filtering records...")
    valid, invalid, summary = validate_and_filter(transactions)

    print("\n----- CLEANING SUMMARY -----")
    print(f"Total records parsed: {summary['total_records']}")
    print(f"Invalid records removed: {summary['invalid_records']}")
    print(f"Valid records after cleaning: {summary['valid_records']}")

    # Step 4: Save cleaned data
    print("\n[4] Saving cleaned data...")
    save_cleaned_data(valid, "output/cleaned_sales_data.txt")

    # Step 5: Sales Metrics
    print("\n[5] Calculating sales metrics...")
    total_revenue, product_revenue, region_revenue, daily_revenue = calculate_sales_metrics(valid)
    top_product, top_value = get_top_product(product_revenue)

    print("\n----- Q3 SALES METRICS -----")
    print(f"Total Revenue: {total_revenue:.2f}")
    print(f"Top Product: {top_product} ({top_value:.2f})")

    # Step 6: API Integration
    print("\n[6] Fetching product data from API...")
    api_products = fetch_all_products()
    product_mapping = create_product_mapping(api_products)

    # Step 7: Enrich Sales Data
    print("[7] Enriching sales data with API info...")
    enriched_data = enrich_sales_data(valid, product_mapping)

    # Step 8: Generate comprehensive report
    print("\n[8] Generating comprehensive report...")
    generate_comprehensive_report(
        summary=summary,
        total_revenue=total_revenue,
        top_product=top_product,
        top_value=top_value,
        region_revenue=region_revenue,
        output_file="output/comprehensive_report.txt"
    )

    print("\n=========== PROCESS COMPLETED ✅ ===========\n")


if __name__ == "__main__":
    main()
