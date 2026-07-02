import snowflake.connector
import pandas as pd

# ── Apni details yahan daalo ──
ACCOUNT  = "tnbsfnv-gs01538"
USER     = "HajiraAzfar"          # jo username tumne signup mein rakha
PASSWORD = "Hajira_0444444"   # 👈 SIRF YEH BADLO
DATABASE = "RETAIL_DW"
SCHEMA   = "STAGING"
WAREHOUSE= "COMPUTE_WH"

print("Snowflake se connect ho rahe hain...")
conn = snowflake.connector.connect(
    account   = ACCOUNT,
    user      = USER,
    password  = PASSWORD,
    database  = DATABASE,
    schema    = SCHEMA,
    warehouse = WAREHOUSE
)
print("✅ Connected!")

def upload(csv_file, table_name):
    print(f"\n{csv_file} upload ho raha hai → {table_name}...")
    df = pd.read_csv(f"generated_data/{csv_file}")
    df.columns = [c.upper() for c in df.columns]
    
    cur = conn.cursor()
    cur.execute(f"TRUNCATE TABLE {table_name}")
    
    cols   = ", ".join(df.columns)
    params = ", ".join(["%s"] * len(df.columns))
    sql    = f"INSERT INTO {table_name} ({cols}) VALUES ({params})"
    
    data = [tuple(row) for row in df.itertuples(index=False)]
    cur.executemany(sql, data)
    conn.commit()
    
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cur.fetchone()[0]
    print(f"  ✅ Done! {count:,} rows uploaded")
    cur.close()

upload("customers.csv",         "STG_CUSTOMERS")
upload("products.csv",          "STG_PRODUCTS")
upload("orders.csv",            "STG_ORDERS")
upload("order_items.csv",       "STG_ORDER_ITEMS")
upload("competitor_prices.csv", "STG_COMPETITOR_PRICES")

conn.close()
print("\n🎉 PART 1 COMPLETE! Sab data Snowflake mein aa gaya!")