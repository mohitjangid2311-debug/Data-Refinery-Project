# E-commerce Product Data Cleaning & Analytics Pipeline

## Project Overview
This project simulates a real-world Data Engineering and Analytics task. In e-commerce platforms, product data uploaded by various sellers is often messy, unstructured, and contains errors. This project implements a robust, Object-Oriented automated pipeline in Python using the `pandas` library to clean, standardize, and extract insights from a raw, noisy dataset.

## Key Features & Technical Skills Demonstrated
- **Data Generation:** Utilized Python to generate a realistic mock dataset containing common data anomalies (missing values, inconsistent formats, invalid entries).
- **Object-Oriented Programming (OOP):** Designed a scalable `EcommDataProcessor` class to encapsulate the data pipeline logic.
- **Data Wrangling (Pandas):** 
  - Standardized inconsistent text formatting.
  - Parsed complex strings using Regular Expressions (Regex) to convert mixed-format currency strings into floats.
  - Imputed missing (NaN) and invalid values using statistical methods (Category Medians).
  - Capped statistical outliers (e.g., ratings > 5.0).
  - Standardized datetime formats across the dataset.
- **System Logging:** Implemented standard Python `logging` for professional tracking, debugging, and auditing of the pipeline execution.
- **Reporting:** Automated the generation of a textual analytical summary report to provide instant business insights (Seller performance, Category breakdowns, Price distributions).

## Files Structure
1. `generate_messy_data.py`: Script to generate `messy_products_data.csv` (1000+ rows) with intentional data errors.
2. `product_data_cleaning.py`: The main OOP pipeline script that processes the data.
3. `cleaning_summary_report.txt`: Auto-generated business insights report.
4. `data_cleaning.log`: The execution log detailing every transformation step.

## How to Run
1. Ensure Python 3.x and pandas are installed (`pip install pandas numpy`).
2. (Optional) Run `python generate_messy_data.py` to generate a fresh batch of raw data.
3. Run the main pipeline:
   ```bash
   python product_data_cleaning.py
   ```
4. Check the generated `cleaned_products_final.csv`, `data_cleaning.log`, and `cleaning_summary_report.txt` files for the output.

## Why this project?
This project was developed to demonstrate practical proficiency in Python, Pandas, Data Cleaning, and Software Engineering best practices (OOP, Logging, modularity) - all of which are critical for Data Analyst and Data Engineering roles.
