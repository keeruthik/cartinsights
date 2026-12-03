import pandas as pd
import streamlit as st
from database import get_engine

engine = get_engine()

@st.cache_data
def load_master_data():
    # Load Features
    df = pd.read_sql("SELECT * FROM order_features", engine)
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'], errors='coerce')
    df = df.dropna(subset=['order_purchase_timestamp'])
    
    if 'review_score' in df.columns:
        df = df.drop(columns=['review_score'])
    
    # Load Customers
    customers = pd.read_sql("SELECT customer_id, customer_city, customer_state FROM customers", engine)
    customers['customer_city'] = customers['customer_city'].str.title()
    
    # Load Items & Products
    order_items = pd.read_sql("SELECT order_id, product_id, seller_id, price, freight_value FROM order_items", engine)
    products = pd.read_sql("""
        SELECT p.product_id, p.product_category_name, t.product_category_name_english AS category
        FROM products p
        LEFT JOIN category_translation t ON p.product_category_name = t.product_category_name
    """, engine)
    
    # Load Reviews
    reviews = pd.read_sql("SELECT order_id, review_score FROM reviews", engine)
    
    return df, customers, order_items, products, reviews