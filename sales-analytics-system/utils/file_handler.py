def read_sales_data(file_path):
    """
    Reads sales data from a file with encoding handling.
    Returns: list of lines (strings)
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()

    except UnicodeDecodeError:
        # If UTF-8 fails, try latin-1
        with open(file_path, "r", encoding="latin-1") as file:
            return file.readlines()

    except FileNotFoundError:
        print("❌ File not found! Please check file path.")
        return []
import os

def save_cleaned_data(cleaned_data, output_file):
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region\n")

        for row in cleaned_data:
            file.write(
                f"{row['TransactionID']}|{row['Date']}|{row['ProductID']}|{row['ProductName']}|"
                f"{row['Quantity']}|{row['UnitPrice']}|{row['CustomerID']}|{row['Region']}\n"
            )

    print(f"✅ Cleaned data saved successfully in: {output_file}")
