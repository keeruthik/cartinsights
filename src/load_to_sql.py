import pandas as pd
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

load_dotenv()
engine = create_engine(
    f"mysql+pymysql://{os.getenv('DB_USER')}:{quote_plus(os.getenv('DB_PASSWORD'))}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)

files = {
    'customers': 'olist_customers_dataset.csv',
    'sellers': 'olist_sellers_dataset.csv',
    'category_translation': 'product_category_name_translation.csv',
    'geolocation': 'olist_geolocation_dataset.csv',
    'products': 'olist_products_dataset.csv',
    'orders': 'olist_orders_dataset.csv',
    'order_items': 'olist_order_items_dataset.csv',
    'payments': 'olist_order_payments_dataset.csv',
    'reviews': 'olist_order_reviews_dataset.csv',
}

# Drop and recreate tables
print("Wiping old tables...")
with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
    for t in reversed(list(files.keys())):
        conn.execute(text(f"DROP TABLE IF EXISTS {t};"))
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

ddl = [
    """CREATE TABLE customers (customer_id VARCHAR(50) PRIMARY KEY, customer_unique_id VARCHAR(50), customer_zip_code_prefix INT, customer_city VARCHAR(100), customer_state VARCHAR(10))""",
    """CREATE TABLE sellers (seller_id VARCHAR(50) PRIMARY KEY, seller_zip_code_prefix INT, seller_city VARCHAR(100), seller_state VARCHAR(10))""",
    """CREATE TABLE category_translation (product_category_name VARCHAR(100) PRIMARY KEY, product_category_name_english VARCHAR(100))""",
    """CREATE TABLE geolocation (geolocation_zip_code_prefix INT, geolocation_lat FLOAT, geolocation_lng FLOAT, geolocation_city VARCHAR(100), geolocation_state VARCHAR(10))""",
    """CREATE TABLE products (product_id VARCHAR(50) PRIMARY KEY, product_category_name VARCHAR(100), product_name_lenght INT, product_description_lenght INT, product_photos_qty INT, product_weight_g INT, product_length_cm INT, product_height_cm INT, product_width_cm INT, FOREIGN KEY (product_category_name) REFERENCES category_translation(product_category_name))""",
    """CREATE TABLE orders (order_id VARCHAR(50) PRIMARY KEY, customer_id VARCHAR(50), order_status VARCHAR(50), order_purchase_timestamp DATETIME, order_approved_at DATETIME, order_delivered_carrier_date DATETIME, order_delivered_customer_date DATETIME, order_estimated_delivery_date DATETIME, FOREIGN KEY (customer_id) REFERENCES customers(customer_id))""",
    """CREATE TABLE order_items (order_id VARCHAR(50), order_item_id INT, product_id VARCHAR(50), seller_id VARCHAR(50), shipping_limit_date DATETIME, price DECIMAL(10,2), freight_value DECIMAL(10,2), PRIMARY KEY (order_id, order_item_id), FOREIGN KEY (order_id) REFERENCES orders(order_id), FOREIGN KEY (product_id) REFERENCES products(product_id), FOREIGN KEY (seller_id) REFERENCES sellers(seller_id))""",
    """CREATE TABLE payments (order_id VARCHAR(50), payment_sequential INT, payment_type VARCHAR(50), payment_installments INT, payment_value DECIMAL(10,2), PRIMARY KEY (order_id, payment_sequential), FOREIGN KEY (order_id) REFERENCES orders(order_id))""",
    """CREATE TABLE reviews (review_id VARCHAR(50) PRIMARY KEY, order_id VARCHAR(50), review_score INT, review_comment_title VARCHAR(255), review_comment_message TEXT, review_creation_date DATETIME, review_answer_timestamp DATETIME, FOREIGN KEY (order_id) REFERENCES orders(order_id))"""
]

with engine.begin() as conn:
    for stmt in ddl:
        conn.execute(text(stmt))

# Load data
with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))

load_order = ['customers', 'sellers', 'category_translation', 'geolocation', 'products', 'orders', 'order_items', 'payments', 'reviews']

for table in load_order:
    path = os.path.join('data', 'raw', files[table])
    df = pd.read_csv(path)
    
    if table == 'geolocation':
        df = df.drop_duplicates(subset=['geolocation_zip_code_prefix'])
    if table == 'reviews':
        df = df.drop_duplicates(subset=['review_id'], keep='last')
        
    df.to_sql(table, engine, if_exists='append', index=False, chunksize=5000)
    print(f"Loaded {table}: {len(df)} rows")

with engine.begin() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))
print("✅ All tables loaded successfully.")