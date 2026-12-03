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

orders = pd.read_sql("SELECT * FROM orders", engine)
order_items = pd.read_sql("SELECT * FROM order_items", engine)
reviews = pd.read_sql("SELECT order_id, review_score FROM reviews", engine)

item_agg = order_items.groupby('order_id').agg(
    order_value=('price', 'sum'), freight_total=('freight_value', 'sum'), item_count=('order_item_id', 'count')
).reset_index()

df = orders.merge(item_agg, on='order_id', how='left').merge(reviews, on='order_id', how='left')

df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'], errors='coerce')
df['order_delivered_customer_date'] = pd.to_datetime(df['order_delivered_customer_date'], errors='coerce')
df['order_estimated_delivery_date'] = pd.to_datetime(df['order_estimated_delivery_date'], errors='coerce')

df['delivery_days'] = (df['order_delivered_customer_date'] - df['order_purchase_timestamp']).dt.days
df['delivery_delay'] = (df['order_delivered_customer_date'] - df['order_estimated_delivery_date']).dt.days
df['is_delayed'] = (df['delivery_delay'] > 0).astype(int)
df['order_month'] = df['order_purchase_timestamp'].dt.strftime('%Y-%m')

df_clean = df[df['order_status'] == 'delivered'].copy()
df_clean = df_clean.dropna(subset=['order_purchase_timestamp'])

for col in ['order_purchase_timestamp', 'order_delivered_customer_date', 'order_estimated_delivery_date']:
    df_clean[col] = df_clean[col].dt.strftime('%Y-%m-%d %H:%M:%S')

with engine.begin() as conn:
    conn.execute(text("DROP TABLE IF EXISTS order_features"))

df_clean.to_sql('order_features', engine, if_exists='replace', index=False)
print(f"Created order_features table with {len(df_clean)} rows.")