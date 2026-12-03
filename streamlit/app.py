import streamlit as st
import pandas as pd
import plotly.express as px
from utils import STATE_MAPPING, LOGO_SVG, CUSTOM_CSS
from queries import load_master_data

# ==========================================
# 1. PAGE CONFIG & BRANDING
# ==========================================
st.set_page_config(page_title="AuraMart Analytics", layout="wide", page_icon="🛍️")

# Apply CSS & Navbar
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
st.markdown('<div class="navbar-brand">🛍️ AuraMart Analytics <span class="nav-badge">Live</span></div>', unsafe_allow_html=True)

# ==========================================
# 2. LOAD DATA
# ==========================================
df, customers, order_items, products, reviews = load_master_data()

# ==========================================
# 3. SIDEBAR & FILTERS
# ==========================================
with st.sidebar:
    st.markdown(f'<div class="logo-container">{LOGO_SVG}<div><p class="logo-text">AuraMart</p><p class="logo-subtext">E-Commerce Analytics</p></div></div>', unsafe_allow_html=True)
    
    st.markdown("### 🔍 Filter Data")
    
    min_date = df['order_purchase_timestamp'].min().date()
    max_date = df['order_purchase_timestamp'].max().date()
    date_range = st.date_input("📅 Date Range", value=(min_date, max_date))
    
    if len(date_range) == 2:
        start = pd.to_datetime(date_range[0])
        end = pd.to_datetime(date_range[1]) + pd.Timedelta(days=1)
        df = df[(df['order_purchase_timestamp'] >= start) & (df['order_purchase_timestamp'] < end)]

    raw_states = sorted(customers['customer_state'].dropna().unique().tolist())
    state_names = [STATE_MAPPING.get(s, s) for s in raw_states]
    selected_state_name = st.selectbox("📍 State", ['All States'] + state_names)

    if selected_state_name != 'All States':
        selected_code = [k for k, v in STATE_MAPPING.items() if v == selected_state_name][0]
        filtered_cust = customers[customers['customer_state'] == selected_code]
        df = df[df['customer_id'].isin(filtered_cust['customer_id'])]
    else:
        filtered_cust = customers

    cities = ['All Cities'] + sorted(filtered_cust['customer_city'].dropna().unique().tolist())
    selected_city = st.selectbox("🏙️ City", cities)

    if selected_city != 'All Cities':
        city_cust = filtered_cust[filtered_cust['customer_city'] == selected_city]
        df = df[df['customer_id'].isin(city_cust['customer_id'])]
        
    st.markdown("---")
    st.markdown("### 📈 Quick Stats")
    st.caption(f"🗄️ Database: `cart2insights`")
    st.caption(f"📊 Total Orders: **{len(df):,}**")
    
    st.markdown("""
        <div class="sidebar-footer">
            <span class="status-dot"></span> System Operational<br>
            Built with Streamlit & MySQL
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# 4. MAIN DASHBOARD
# ==========================================
st.title("📊 Performance Dashboard")
display_location = selected_city if selected_city != 'All Cities' else selected_state_name
st.caption(f"Showing live data for: **{display_location}**")

# Pre-merge safely
df_cust = df.merge(customers, on='customer_id', how='left')
df_items = order_items[order_items['order_id'].isin(df['order_id'])]
df_items_prod = df_items.merge(products, on='product_id', how='left')
filtered_reviews = reviews[reviews['order_id'].isin(df['order_id'])]

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Business Overview", "📈 Sales Analysis", "👥 Customer Analysis", 
    "🏪 Seller & Product", "🚚 Delivery Analysis", "⭐ Customer Experience"
])

# ------------------------------------------
# TAB 1: BUSINESS OVERVIEW
# ------------------------------------------
with tab1:
    st.subheader("Business Snapshot")
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Revenue", f"₹ {df['order_value'].sum():,.0f}")
    c2.metric("Total Orders", f"{len(df):,}")
    c3.metric("Total Customers", f"{df['customer_id'].nunique():,}")
    
    c4, c5, c6 = st.columns(3)
    c4.metric("Total Sellers", f"{df_items['seller_id'].nunique():,}")
    c5.metric("Avg Order Value", f"₹ {df['order_value'].mean():,.2f}")
    c6.metric("Avg Review Score", f"{filtered_reviews['review_score'].mean():.2f} / 5.0")

    st.markdown("<br>", unsafe_allow_html=True)
    monthly = (df.assign(month=df['order_purchase_timestamp'].dt.to_period('M').astype(str))
                 .groupby('month', as_index=False)['order_value'].sum())
    fig = px.area(monthly, x='month', y='order_value', title="Monthly Revenue Trend", color_discrete_sequence=['#4A90E2'])
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------
# TAB 2: SALES ANALYSIS
# ------------------------------------------
with tab2:
    st.subheader("Sales Analysis")
    col1, col2 = st.columns(2)
    cat_rev = df_items_prod.groupby('category')['price'].sum().nlargest(10).reset_index()
    fig2 = px.bar(cat_rev, x='price', y='category', orientation='h', title="Top Categories by Revenue", color_discrete_sequence=['#4A90E2'])
    fig2.update_layout(yaxis={'categoryorder':'total ascending'}, plot_bgcolor='rgba(0,0,0,0)')
    col1.plotly_chart(fig2, use_container_width=True)
    
    top_prod = df_items_prod.groupby('product_id')['price'].sum().nlargest(10).reset_index()
    fig3 = px.bar(top_prod, x='product_id', y='price', title="Top 10 Products (Revenue)", color_discrete_sequence=['#1ABC9C'])
    fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col2.plotly_chart(fig3, use_container_width=True)
    
    state_rev = df_cust.groupby('customer_state')['order_value'].sum().nlargest(10).reset_index()
    state_rev['customer_state'] = state_rev['customer_state'].map(STATE_MAPPING)
    fig4 = px.bar(state_rev, x='customer_state', y='order_value', title="Top 10 States by Revenue", color_discrete_sequence=['#9B59B6'])
    fig4.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig4, use_container_width=True)

# ------------------------------------------
# TAB 3: CUSTOMER ANALYSIS
# ------------------------------------------
with tab3:
    st.subheader("Customer Analysis")
    col1, col2 = st.columns(2)
    
    cust_dist = df_cust.groupby('customer_state').size().reset_index(name='count')
    cust_dist['customer_state'] = cust_dist['customer_state'].map(STATE_MAPPING)
    fig5 = px.bar(cust_dist.sort_values('count', ascending=False).head(10), x='customer_state', y='count', title="Customer Distribution (Top 10 States)", color_discrete_sequence=['#F39C12'])
    fig5.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col1.plotly_chart(fig5, use_container_width=True)
    
    cust_orders = df.groupby('customer_id').size().reset_index(name='count')
    cust_orders['type'] = cust_orders['count'].apply(lambda x: 'Repeat' if x > 1 else 'New')
    fig6 = px.pie(cust_orders, names='type', title="Repeat vs New Customers", hole=0.5, color_discrete_sequence=['#4A90E2', '#2ECC71'])
    fig6.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col2.plotly_chart(fig6, use_container_width=True)
    
    fig7 = px.histogram(df, x='order_value', nbins=50, title="Customer Spending Distribution", color_discrete_sequence=['#4A90E2'])
    fig7.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig7, use_container_width=True)
    
    st.markdown("### 🏆 Top 10 Customers by Spend")
    top_cust = df.groupby('customer_id')['order_value'].sum().nlargest(10).reset_index()
    st.dataframe(top_cust, use_container_width=True)

# ------------------------------------------
# TAB 4: SELLER & PRODUCT ANALYSIS
# ------------------------------------------
with tab4:
    st.subheader("Seller & Product Analysis")
    col1, col2 = st.columns(2)
    
    seller_rev = df_items.groupby('seller_id')['price'].sum().nlargest(10).reset_index()
    fig8 = px.bar(seller_rev, x='seller_id', y='price', title="Top 10 Sellers by Revenue", color_discrete_sequence=['#E74C3C'])
    fig8.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col1.plotly_chart(fig8, use_container_width=True)
    
    seller_rating = df_items.merge(reviews, on='order_id').groupby('seller_id')['review_score'].mean().nlargest(10).reset_index()
    fig9 = px.bar(seller_rating, x='seller_id', y='review_score', title="Top 10 Sellers by Avg Rating", color_discrete_sequence=['#2ECC71'])
    fig9.update_yaxes(range=[0, 5])
    fig9.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col2.plotly_chart(fig9, use_container_width=True)
    
    cat_perf = df_items_prod.groupby('category')['price'].mean().nlargest(10).reset_index()
    fig10 = px.bar(cat_perf, x='category', y='price', title="Top 10 Categories by Avg Product Price", color_discrete_sequence=['#1ABC9C'])
    fig10.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig10, use_container_width=True)

# ------------------------------------------
# TAB 5: DELIVERY ANALYSIS
# ------------------------------------------
with tab5:
    st.subheader("Delivery Analysis")
    c1, c2 = st.columns(2)
    c1.metric("Avg Delivery Time", f"{df['delivery_days'].mean():.1f} Days")
    c2.metric("Delay Percentage", f"{(df['is_delayed'].mean() * 100):.1f}%")
    
    col1, col2 = st.columns(2)
    delay_counts = df['is_delayed'].value_counts().reset_index()
    delay_counts['Status'] = delay_counts['is_delayed'].map({0: 'On-Time', 1: 'Delayed'})
    fig11 = px.pie(delay_counts, names='Status', values='count', title="On-Time vs Delayed Orders", hole=0.4,
                   color='Status', color_discrete_map={'On-Time':'#2ECC71', 'Delayed':'#E74C3C'})
    fig11.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col1.plotly_chart(fig11, use_container_width=True)
    
    loc_delay = df_cust.groupby('customer_state')['delivery_days'].mean().reset_index()
    loc_delay['customer_state'] = loc_delay['customer_state'].map(STATE_MAPPING)
    fig12 = px.bar(loc_delay.sort_values('delivery_days', ascending=False).head(10), x='customer_state', y='delivery_days', title="Slowest States by Avg Delivery Days", color_discrete_sequence=['#E74C3C'])
    fig12.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col2.plotly_chart(fig12, use_container_width=True)
    
    fig13 = px.box(df.merge(reviews, on='order_id').dropna(subset=['review_score']), x='is_delayed', y='review_score', 
                   title="Delivery Delay vs Review Score", labels={'is_delayed':'Is Delayed (1=Yes)'},
                   color='is_delayed', color_discrete_sequence=['#2ECC71', '#E74C3C'])
    fig13.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig13, use_container_width=True)
    
    st.error("🚨 **Critical Insight:** Delayed orders average **2.27 stars**, compared to **4.29 stars** for on-time orders. Prioritizing logistics is critical to customer satisfaction.")

# ------------------------------------------
# TAB 6: CUSTOMER EXPERIENCE
# ------------------------------------------
with tab6:
    st.subheader("Customer Experience")
    col1, col2 = st.columns(2)
    
    fig14 = px.histogram(df.merge(reviews, on='order_id').dropna(subset=['review_score']), x='review_score', nbins=5, title="Review Score Distribution", color_discrete_sequence=['#F39C12'])
    fig14.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col1.plotly_chart(fig14, use_container_width=True)
    
    df_rev_cat = df_items_prod.merge(reviews, on='order_id')
    cat_rating = df_rev_cat.groupby('category')['review_score'].mean().nlargest(10).reset_index()
    fig15 = px.bar(cat_rating, x='category', y='review_score', title="Top 10 Categories by Avg Rating", color_discrete_sequence=['#4A90E2'])
    fig15.update_yaxes(range=[0, 5])
    fig15.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    col2.plotly_chart(fig15, use_container_width=True)
    
    fig16 = px.scatter(df.merge(reviews, on='order_id').dropna(subset=['review_score', 'delivery_days']), 
                       x='delivery_days', y='review_score', opacity=0.3,
                       title="Rating vs Delivery Performance (Days to Deliver)",
                       color_discrete_sequence=['#9B59B6'])
    fig16.update_layout(plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig16, use_container_width=True)