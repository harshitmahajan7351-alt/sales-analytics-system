\# Sales Analytics System (Python)



\## 📌 Project Overview

This project reads sales transaction data from a file, cleans invalid records, and generates sales analytics reports.



\## 📂 Folder Structure

sales-analytics-system/

├── main.py

├── requirements.txt

├── README.md

├── data/

│   └── sales\_data.txt

├── utils/

│   ├── data\_processor.py

│   ├── file\_handler.py

│   └── analytics.py

└── output/

&nbsp;   ├── cleaned\_sales\_data.txt

&nbsp;   └── sales\_report.txt



\## ✅ Features

\- Reads sales data from `data/sales\_data.txt`

\- Removes invalid records based on rules:

&nbsp; - Missing CustomerID or Region

&nbsp; - Quantity <= 0

&nbsp; - UnitPrice <= 0

&nbsp; - TransactionID not starting with "T"

\- Cleans valid records:

&nbsp; - Removes commas from ProductName (Example: Mouse,Wireless → MouseWireless)

&nbsp; - Removes commas from UnitPrice (Example: 1,500 → 1500)

\- Generates Sales Report:

&nbsp; - Total Transactions

&nbsp; - Total Revenue

&nbsp; - Region-wise Sales

&nbsp; - Top Selling Product



\## ▶️ How to Run the Project

\### Step 1: Open CMD (Command Prompt)

Press \*\*Windows + R\*\*, type `cmd`, and press Enter.



\### Step 2: Go to the project folder

Example:

```bash

cd C:\\Users\\harsh\\OneDrive\\Desktop\\sales-analytics-system



