import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker()
Faker.seed(42)
random.seed(42)
np.random.seed(42)

os.makedirs("generated_data", exist_ok=True)

# --- 1. CUSTOMERS (10,000 rows) ---
print("Customers generate ho rahe hain...")
customers = []
cities = ["Karachi","Lahore","Islamabad","Rawalpindi","Peshawar","Multan","Quetta","Faisalabad"]
for i in range(1, 10001):
    customers.append({
        "customer_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.unique.email(),
        "phone": fake.phone_number(),
        "city": random.choice(cities),
        "gender": random.choice(["Male","Female","Other"]),
        "age": random.randint(18, 65),
        "registration_date": fake.date_between(start_date="-3y", end_date="today")
    })
df_customers = pd.DataFrame(customers)
df_customers.to_csv("generated_data/customers.csv", index=False)
print(f"  Done! {len(df_customers)} customers")

# --- 2. PRODUCTS (500 rows) ---
print("Products generate ho rahe hain...")
categories = ["Electronics","Clothing","Home & Kitchen","Books","Sports","Beauty","Toys","Groceries"]
products = []
for i in range(1, 501):
    cost = round(random.uniform(100, 5000), 2)
    products.append({
        "product_id": i,
        "product_name": fake.catch_phrase(),
        "category": random.choice(categories),
        "retail_price": round(cost * random.uniform(1.3, 2.5), 2),
        "base_cost": cost,
        "sku": fake.unique.bothify("SKU-????-####"),
        "supplier": fake.company()
    })
df_products = pd.DataFrame(products)
df_products.to_csv("generated_data/products.csv", index=False)
print(f"  Done! {len(df_products)} products")

# --- 3. ORDERS (50,000 rows) ---
print("Orders generate ho rahe hain... (thoda time lagega)")
orders = []
start = datetime(2024, 1, 1)
end   = datetime(2024, 12, 31)
for i in range(1, 50001):
    order_date = start + timedelta(seconds=random.randint(0, int((end-start).total_seconds())))
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 10000),
        "order_date": order_date.date(),
        "order_status": random.choice(["Completed","Completed","Completed","Shipped","Returned","Cancelled"]),
        "payment_method": random.choice(["Credit Card","Cash on Delivery","JazzCash","EasyPaisa"]),
        "discount_pct": random.choice([0, 0, 5, 10, 15, 20])
    })
df_orders = pd.DataFrame(orders)
df_orders.to_csv("generated_data/orders.csv", index=False)
print(f"  Done! {len(df_orders)} orders")

# --- 4. ORDER ITEMS (150,000 rows) ---
print("Order items generate ho rahe hain... (thoda aur time)")
items = []
item_id = 1
for oid in range(1, 50001):
    n = random.randint(2, 4)
    for _ in range(n):
        if item_id > 150000:
            break
        pid   = random.randint(1, 500)
        price = df_products.loc[df_products.product_id == pid, "retail_price"].values[0]
        cost  = df_products.loc[df_products.product_id == pid, "base_cost"].values[0]
        qty   = random.randint(1, 4)
        items.append({
            "item_id":    item_id,
            "order_id":   oid,
            "product_id": pid,
            "quantity":   qty,
            "unit_price": price,
            "unit_cost":  cost,
            "line_total": round(price * qty, 2)
        })
        item_id += 1

df_items = pd.DataFrame(items)
df_items.to_csv("generated_data/order_items.csv", index=False)
print(f"  Done! {len(df_items)} order items")

print("\n✅ SAB DONE! generated_data folder mein check karo")
print(f"   customers.csv   : {len(df_customers):,}")
print(f"   products.csv    : {len(df_products):,}")
print(f"   orders.csv      : {len(df_orders):,}")
print(f"   order_items.csv : {len(df_items):,}")