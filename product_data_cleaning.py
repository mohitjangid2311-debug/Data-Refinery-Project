import pandas as pd
import numpy as np
import logging
from datetime import datetime
import os

# Set up logging for professional tracking
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("data_cleaning.log"),
        logging.StreamHandler()
    ]
)

class EcommDataProcessor:
    """
    A class to handle the loading, cleaning, and exporting of E-commerce product data.
    """
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.cleaned_df = None

    def load_data(self):
        """Load data from CSV file."""
        try:
            logging.info(f"Loading data from {self.file_path}")
            self.df = pd.read_csv(self.file_path)
            logging.info(f"Successfully loaded {self.df.shape[0]} rows and {self.df.shape[1]} columns.")
        except FileNotFoundError:
            logging.error(f"File {self.file_path} not found.")
            raise
        except Exception as e:
            logging.error(f"Error loading data: {str(e)}")
            raise

    def clean_currency_and_convert(self, price_series):
        """Removes currency symbols and commas, converts to numeric."""
        # Remove commas, Rs., ₹, $, whitespace and convert to numeric
        cleaned = price_series.astype(str).str.replace(r'[^\d.]', '', regex=True)
        # Convert empty strings to NaN
        cleaned = pd.to_numeric(cleaned, errors='coerce')
        return cleaned

    def process_data(self):
        """Execute the full data cleaning pipeline."""
        if self.df is None:
            logging.error("Data not loaded. Call load_data() first.")
            return

        logging.info("Starting data cleaning pipeline...")
        df_clean = self.df.copy()

        # 1. Remove duplicate rows
        initial_rows = len(df_clean)
        df_clean = df_clean.drop_duplicates()
        logging.info(f"Removed {initial_rows - len(df_clean)} duplicate rows.")

        # 2. Clean 'Category' column (standardize text)
        df_clean['Category'] = df_clean['Category'].astype(str).str.strip().str.title()
        df_clean['Category'] = df_clean['Category'].replace('Nan', np.nan)
        
        # Fill missing categories with 'Unknown'
        missing_cat = df_clean['Category'].isna().sum()
        df_clean['Category'] = df_clean['Category'].fillna('Unknown')
        logging.info(f"Standardized categories. Filled {missing_cat} missing categories with 'Unknown'.")

        # 3. Clean 'Price' column
        df_clean['Price'] = self.clean_currency_and_convert(df_clean['Price'])
        
        # Handle invalid prices (<= 0 or NaN)
        invalid_prices = df_clean[(df_clean['Price'] <= 0) | (df_clean['Price'].isna())].shape[0]
        
        # Impute missing/invalid prices with the median price of their respective category
        df_clean.loc[df_clean['Price'] <= 0, 'Price'] = np.nan
        df_clean['Price'] = df_clean.groupby('Category')['Price'].transform(lambda x: x.fillna(x.median()))
        
        # If any remain NaN (e.g., entire category was NaN), fill with global median
        df_clean['Price'] = df_clean['Price'].fillna(df_clean['Price'].median())
        logging.info(f"Cleaned prices. Imputed {invalid_prices} missing/invalid prices using category medians.")

        # 4. Clean 'Rating' column (cap at 5.0, fill missing with median)
        out_of_bounds = df_clean[df_clean['Rating'] > 5.0].shape[0]
        df_clean.loc[df_clean['Rating'] > 5.0, 'Rating'] = 5.0
        
        missing_ratings = df_clean['Rating'].isna().sum()
        df_clean['Rating'] = df_clean['Rating'].fillna(df_clean['Rating'].median())
        logging.info(f"Cleaned ratings. Capped {out_of_bounds} ratings > 5.0. Filled {missing_ratings} missing ratings.")

        # 5. Standardize Date format
        try:
            df_clean['Date_Added'] = pd.to_datetime(df_clean['Date_Added'], format='mixed', errors='coerce')
            df_clean['Date_Added'] = df_clean['Date_Added'].dt.strftime('%Y-%m-%d')
            logging.info("Standardized 'Date_Added' column format to YYYY-MM-DD.")
        except Exception as e:
            logging.warning(f"Could not parse dates completely: {e}")

        self.cleaned_df = df_clean
        logging.info("Data cleaning pipeline completed successfully.")

    def generate_summary_report(self, output_file="cleaning_summary_report.txt"):
        """Generates a text-based summary report of the cleaned dataset."""
        if self.cleaned_df is None:
            logging.error("Cleaned data not available for report.")
            return
            
        logging.info(f"Generating summary report: {output_file}")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("="*50 + "\n")
            f.write("E-COMMERCE DATA CLEANING SUMMARY REPORT\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*50 + "\n\n")
            
            f.write("1. DATASET OVERVIEW\n")
            f.write("-" * 20 + "\n")
            f.write(f"Total Products Processed: {len(self.cleaned_df)}\n")
            f.write(f"Total Features (Columns): {len(self.cleaned_df.columns)}\n\n")
            
            f.write("2. CATEGORY BREAKDOWN\n")
            f.write("-" * 20 + "\n")
            category_counts = self.cleaned_df['Category'].value_counts()
            for cat, count in category_counts.items():
                f.write(f" - {cat}: {count} products\n")
            f.write("\n")
            
            f.write("3. PRICE STATISTICS (INR)\n")
            f.write("-" * 20 + "\n")
            f.write(f" Average Price: ₹{self.cleaned_df['Price'].mean():.2f}\n")
            f.write(f" Maximum Price: ₹{self.cleaned_df['Price'].max():.2f}\n")
            f.write(f" Minimum Price: ₹{self.cleaned_df['Price'].min():.2f}\n\n")
            
            f.write("4. SELLER PERFORMANCE (Avg Rating)\n")
            f.write("-" * 20 + "\n")
            seller_ratings = self.cleaned_df.groupby('Seller')['Rating'].mean().sort_values(ascending=False)
            for seller, rating in seller_ratings.items():
                f.write(f" - {seller}: {rating:.2f} / 5.0\n")
            
        logging.info("Summary report generated successfully.")

    def export_data(self, output_path="cleaned_products_final.csv"):
        """Export the cleaned DataFrame to a CSV file."""
        if self.cleaned_df is not None:
            self.cleaned_df.to_csv(output_path, index=False)
            logging.info(f"Cleaned dataset successfully saved to '{output_path}'.")
        else:
            logging.error("No cleaned data available to export.")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("[SYSTEM] ENTERPRISE DATA PIPELINE INITIALIZING...")
    print("="*50 + "\n")
    
    # Initialize the processor with our messy dataset
    processor = EcommDataProcessor("messy_products_data.csv")
    
    # Run the pipeline steps
    processor.load_data()
    processor.process_data()
    processor.generate_summary_report()
    processor.export_data()
    
    print("\n" + "="*50)
    print("[SUCCESS] DATA PIPELINE COMPLETED SUCCESSFULLY.")
    print("Check 'data_cleaning.log' for detailed execution logs.")
    print("Check 'cleaning_summary_report.txt' for insights.")
    print("="*50 + "\n")
