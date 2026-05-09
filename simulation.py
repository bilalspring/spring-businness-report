"""
SpringLane - Data Simulation Script
=====================================
This script generates fake retail purchase data and saves it
as JSON files in the FakeData/ folder. These JSON files are
then consumed by springlane_analysis.py to produce reports.

Run this script first to generate data, then run the analysis.

Usage:
    python simulation.py
"""

import json
import os
import random
from datetime import datetime, timedelta


NUM_TRANSACTIONS = 50       # number of purchase transactions
NUM_DAYS = 30               # transactions spread over this many days
START_DATE = "2026-02-01"   # first possible purchase date
OUTPUT_DIR = "FakeData"     # folder where JSON files are saved



# This is the list of products available in the store.
# Each product has an id, name, category, price, and stock level.
PRODUCTS = [
    {"id": "P001", "name": "T-Shirt Basique",  "category": "Tops",      "price": 19.99, "stock": 45},
    {"id": "P002", "name": "Jean Slim",         "category": "Bottoms",   "price": 49.99, "stock": 30},
    {"id": "P003", "name": "Veste en Jean",     "category": "Outerwear", "price": 79.99, "stock": 15},
    {"id": "P004", "name": "Robe d'Ete",        "category": "Dresses",   "price": 39.99, "stock": 25},
    {"id": "P005", "name": "Pull en Laine",     "category": "Tops",      "price": 59.99, "stock": 20},
    {"id": "P006", "name": "Short Chino",       "category": "Bottoms",   "price": 29.99, "stock": 35},
    {"id": "P007", "name": "Chemise Lin",       "category": "Tops",      "price": 44.99, "stock": 18},
    {"id": "P008", "name": "Jupe Plissee",      "category": "Dresses",   "price": 34.99, "stock": 22},
    {"id": "P009", "name": "Manteau Long",      "category": "Outerwear", "price": 99.99, "stock": 10},
    {"id": "P010", "name": "Combinaison",       "category": "Dresses",   "price": 49.99, "stock": 28},
    
]



# Fake customers with basic demographic info.
# In production, this comes from the SpringLane app user database.
CUSTOMERS = [
    {"customer_id": "C001", "name": "Alice",  "gender": "F", "age": 23},
    {"customer_id": "C002", "name": "Bruno",  "gender": "M", "age": 34},
    {"customer_id": "C003", "name": "Chloe",  "gender": "F", "age": 28},
    {"customer_id": "C004", "name": "David",  "gender": "M", "age": 41},
    {"customer_id": "C005", "name": "Emma",   "gender": "F", "age": 19},
    {"customer_id": "C006", "name": "Farid",  "gender": "M", "age": 36},
    {"customer_id": "C007", "name": "Gina",   "gender": "F", "age": 45},
    {"customer_id": "C008", "name": "Hugo",   "gender": "M", "age": 27},
    {"customer_id": "C009", "name": "Ines",   "gender": "F", "age": 31},
    {"customer_id": "C010", "name": "Jules",  "gender": "M", "age": 22},
    {"customer_id": "C011", "name": "Karen",  "gender": "F", "age": 29},
    {"customer_id": "C012", "name": "Leo",    "gender": "F", "age": 38},
    {"customer_id": "C013", "name": "Mia",    "gender": "F", "age": 26},
    {"customer_id": "C014", "name": "Nicolas","gender": "M", "age": 33},
]



# This function creates random purchase transactions by
# picking a random customer and a random product for each one.
def generate_transactions():
    """Generate a list of fake purchase transactions."""

    random.seed(42)
    base_date = datetime.strptime(START_DATE, "%Y-%m-%d")

    transactions = []
    for i in range(NUM_TRANSACTIONS):
        # Pick a random customer and product
        customer = random.choice(CUSTOMERS)
        product = random.choice(PRODUCTS)

        # Random quantity between 1 and 3
        qty = random.randint(1, 3)

        # Random date within the configured period
        day_offset = random.randint(0, NUM_DAYS - 1)
        purchase_date = base_date + timedelta(days=day_offset)

        # Build the transaction record
        transaction = {
            "date": purchase_date.strftime("%Y-%m-%d"),
            "customer_id": customer["customer_id"],
            "customer_name": customer["name"],
            "gender": customer["gender"],
            "age": customer["age"],
            "product_id": product["id"],
            "product_name": product["name"],
            "category": product["category"],
            "unit_price": product["price"],
            "quantity": qty,
            "total": round(product["price"] * qty, 2),
        }
        transactions.append(transaction)

    return transactions


# We save two files:
#   - products.json  -> the product catalog with stock levels
#   - transactions.json -> all purchase transactions
def save_to_json(products, transactions, output_dir):
    """Save products and transactions as JSON files."""

    # Create output folder if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Save products
    products_path = os.path.join(output_dir, "products.json")
    with open(products_path, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    print(f"  -> Saved {len(products)} products to {products_path}")

    # Save transactions
    transactions_path = os.path.join(output_dir, "transactions.json")
    with open(transactions_path, "w", encoding="utf-8") as f:
        json.dump(transactions, f, indent=2, ensure_ascii=False)
    print(f"  -> Saved {len(transactions)} transactions to {transactions_path}")


def main():
    print("=" * 50)
    print("SpringLane - Data Simulation")
    print("=" * 50)

    print("\n[1/2] Generating fake transactions...")
    transactions = generate_transactions()

    print("[2/2] Saving to JSON...")
    save_to_json(PRODUCTS, transactions, OUTPUT_DIR)

    print(f"\nDone! Data saved in '{OUTPUT_DIR}/' folder.")
    print("You can now run: python springlane_analysis.py")


if __name__ == "__main__":
    main()
