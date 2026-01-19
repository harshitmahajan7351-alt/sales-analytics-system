def parse_transactions(lines):
    """
    Parses lines into a list of transaction dictionaries.
    Cleans commas in ProductName and UnitPrice.
    Returns: list of dictionaries
    """

    transactions = []

    for line in lines:
        line = line.strip()

        # Skip empty line
        if line == "":
            continue

        # Skip header
        if line.startswith("TransactionID"):
            continue

        parts = line.split("|")

        # If not exactly 8 columns, skip
        if len(parts) != 8:
            continue

        transaction_id, date, product_id, product_name, quantity, unit_price, customer_id, region = parts

        # Clean ProductName commas
        product_name = product_name.replace(",", "")

        # Clean UnitPrice commas
        unit_price = unit_price.replace(",", "")

        # Convert quantity and unit_price
        try:
            quantity = int(quantity)
            unit_price = float(unit_price)
        except:
            continue

        transactions.append({
            "TransactionID": transaction_id.strip(),
            "Date": date.strip(),
            "ProductID": product_id.strip(),
            "ProductName": product_name.strip(),
            "Quantity": quantity,
            "UnitPrice": unit_price,
            "CustomerID": customer_id.strip(),
            "Region": region.strip()
        })

    return transactions
def validate_and_filter(transactions):
    """
    Filters invalid transactions using rules:
    - CustomerID missing -> invalid
    - Region missing -> invalid
    - Quantity <= 0 -> invalid
    - UnitPrice <= 0 -> invalid
    - TransactionID not starting with 'T' -> invalid

    Returns:
    valid_transactions, invalid_transactions, summary
    """

    valid_transactions = []
    invalid_transactions = []

    for t in transactions:

        if not t["TransactionID"].startswith("T"):
            invalid_transactions.append(t)
            continue

        if t["CustomerID"] == "" or t["Region"] == "":
            invalid_transactions.append(t)
            continue

        if t["Quantity"] <= 0:
            invalid_transactions.append(t)
            continue

        if t["UnitPrice"] <= 0:
            invalid_transactions.append(t)
            continue

        valid_transactions.append(t)

    summary = {
        "total_records": len(transactions),
        "valid_records": len(valid_transactions),
        "invalid_records": len(invalid_transactions)
    }

    return valid_transactions, invalid_transactions, summary
def enrich_sales_data(valid_transactions, product_mapping):
    """
    Add API product info into each transaction
    Returns: enriched list of transactions
    """

    enriched = []

    for t in valid_transactions:
        new_t = t.copy()

        # Example mapping: ProductID = P101 → take 101
        product_code = t["ProductID"].replace("P", "").strip()

        api_info = product_mapping.get(product_code)

        if api_info:
            new_t["API_Title"] = api_info.get("title")
            new_t["API_Category"] = api_info.get("category")
            new_t["API_Brand"] = api_info.get("brand")
            new_t["API_Price"] = api_info.get("price")
            new_t["API_Rating"] = api_info.get("rating")
        else:
            new_t["API_Title"] = None
            new_t["API_Category"] = None
            new_t["API_Brand"] = None
            new_t["API_Price"] = None
            new_t["API_Rating"] = None

        enriched.append(new_t)

    return enriched
