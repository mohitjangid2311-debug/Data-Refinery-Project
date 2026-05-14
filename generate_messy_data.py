import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_messy_data(num_rows=1000):
    np.random.seed(42)
    random.seed(42)
    
    products = ['Wireless Mouse', 'Gaming Keyboard', 'Bluetooth Speaker', 'Monitor', 'Office Chair', 
                'Running Shoes', 'Backpack', 'Coffee Maker', 'Desk Lamp', 'Smartphone']
    categories = ['Electronics', 'Accessories', 'Furniture', 'Footwear', 'Appliances']
    sellers = ['TechStore', 'GadgetHub', 'FurniturePlus', 'ShoeMart', 'HomeGoods', 'ElectroWorld']
    
    data = []
    
    for _ in range(num_rows):
        product = random.choice(products)
        
        # Introduce case inconsistencies and leading/trailing spaces
        if random.random() < 0.2:
            category = random.choice(categories).lower()
        elif random.random() < 0.2:
            category = random.choice(categories).upper()
        else:
            category = random.choice(categories)
        if random.random() < 0.1:
            category = f"  {category}  "
            
        # Missing categories
        if random.random() < 0.05:
            category = np.nan
            
        # Prices with currency symbols and commas
        base_price = random.randint(500, 50000)
        if random.random() < 0.3:
            price_str = f"₹{base_price:,}"
        elif random.random() < 0.3:
            price_str = f"Rs. {base_price}"
        else:
            price_str = str(base_price)
            
        # Missing prices
        if random.random() < 0.05:
            price_str = np.nan
            
        # Negative/Invalid Prices
        if random.random() < 0.02:
            price_str = str(-base_price)
            
        seller = random.choice(sellers)
        
        # Random Ratings between 1.0 and 5.0, with some out of bounds
        rating = round(random.uniform(1.0, 5.0), 1)
        if random.random() < 0.05:
            rating = round(random.uniform(5.1, 10.0), 1) # Out of bounds rating
        if random.random() < 0.1:
            rating = np.nan # Missing rating
            
        # Dates in different formats
        base_date = datetime.now() - timedelta(days=random.randint(1, 365))
        if random.random() < 0.5:
            date_added = base_date.strftime("%Y-%m-%d")
        else:
            date_added = base_date.strftime("%d/%m/%Y")
            
        data.append([product, category, price_str, seller, rating, date_added])
        
    df = pd.DataFrame(data, columns=['Product_Name', 'Category', 'Price', 'Seller', 'Rating', 'Date_Added'])
    
    # Introduce duplicate rows
    duplicates = df.sample(frac=0.05, random_state=42)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Shuffle dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    df.to_csv("messy_products_data.csv", index=False)
    print("Generated messy_products_data.csv with", len(df), "rows.")

if __name__ == "__main__":
    generate_messy_data()
