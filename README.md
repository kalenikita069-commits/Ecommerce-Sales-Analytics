# Ecommerce-Sales-Analytics
E-commerce Sales Analysis using Python, SQL, Excel and Power BI

## Project Overview
This is an end-to-end E-commerce Sales Analysis project using Python, SQL, Excel, and Power BI.

The main objective of this project is to clean raw e-commerce data, perform data analysis, store data in a database, and create an interactive dashboard to understand sales performance and business insights.

## Tools & Technologies
- Python: Pandas, NumPy for data cleaning and preprocessing.
- SQL: PostgreSQL for database management and data analysis.
- Microsoft Excel: Data cleaning, formatting, and analysis.
- Power BI: Interactive dashboard creation and data visualization.

## Project Workflow

1. Data Collection: Imported the raw e-commerce dataset.
2. Data Cleaning in Excel: Worked on cleaning and organizing the dataset.
3. Python Data Cleaning: Handled missing values, duplicate/inconsistent data, invalid records, and data types.
4. Feature Engineering: Created Sales, Net Amount, Profit, Month, Year, and Weekday columns.
5. SQL Analysis: Used PostgreSQL to store the cleaned dataset and perform database analysis.
6. Power BI Visualization: Created an interactive dashboard to understand sales performance.

## Dataset Description

The project dataset contains e-commerce order information, including:
- Order ID and Order Date
- Customer Name and Email
- Phone Number
- City and State
- Product and Category
- Quantity and Unit Price
- Discount
- Payment Mode
- Order Status
- Delivery Date

## Data Cleaning

Data cleaning was performed using Excel and Python.

Python operations included:
- Handling missing and invalid values.
- Removing extra spaces.
- Standardizing customer names and locations.
- Validating email records.
- Converting date and numeric columns.
- Removing zero and negative quantities.
- Handling missing discounts and phone numbers.

## Feature Engineering

Created additional columns:
- Sales = Quantity × Unit Price
- Net Amount = Sales after Discount
- Profit = 20% of Net Amount (assumed margin)
- Month
- Year
- Weekday

## SQL (PostgreSQL)

- Created a PostgreSQL database.
- Imported cleaned data into the database.
- Stored records in the orders table.
- Used SQL for querying and analysing sales data.

## Power BI Dashboard

Created an interactive dashboard to visualize e-commerce sales performance and explore business insights.

## Project Files

- `Ecommerce_Unclean_Project.xlsx` – Original dataset.
- `Ecommerce_Cleaned_Project.xlsx` – Cleaned Excel workbook.
- `Ecommerce.py` – Python data cleaning script.
- `Clean_Ecommerce.csv` – Cleaned dataset.
- `Sales_dashborad.pbix` – Power BI dashboard.

## Key Learning Outcomes

- Data cleaning and preprocessing.
- Excel data handling.
- Python with Pandas and NumPy.
- SQL database management and queries.
- Power BI dashboard development.
- End-to-end data analytics workflow.

