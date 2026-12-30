# Excel Cleaner

A Python web app that cleans messy Excel files and gives back a tidy version.

## Features
- Upload any .xlsx file and preview it
- Trims extra spaces and fixes upper and lower case in text columns
- Turns text into real numbers and leaves invalid values blank for review
- Fills missing text with "Unknown"
- Removes duplicate rows
- Shows the row count before and after cleaning
- Compares data quality before and after cleaning in a chart
- Downloads the clean table as a new Excel file

## How to run
    git clone https://github.com/anargaziev/06-ExcelCleaner.git
    cd 06-ExcelCleaner
    pip install -r requirements.txt
    streamlit run main.py

## Try it
Upload `messy_customers.xlsx`, a small sample with made-up data.
Choose `name` and `city` as text columns and `price` as a number column.

## Technologies
Python, Pandas, Streamlit, Plotly, openpyxls