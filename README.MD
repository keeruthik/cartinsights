# 🛒 AuraMart Analytics: Decoding E-Commerce Performance

##  Project Overview
An e-commerce platform generates massive amounts of data across orders, customers, products, sellers, payments, and reviews. **AuraMart Analytics** is an end-to-end data analytics project that extracts raw data, cleans it in memory, loads it into a relational MySQL database, performs statistical hypothesis testing, and visualizes the findings on an interactive Streamlit dashboard.

The goal is to uncover meaningful business insights related to sales trends, delivery performance, and customer satisfaction to drive data-driven decision-making.

## Project Structure
Cart_insights/
│
├── data/
│   └── raw/                  # Original CSV datasets (ignored in Git)
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_data_cleaning.ipynb
│   ├── 04_sql_analysis.ipynb
│   ├── 05_feature_engineering.ipynb
│   ├── 06_eda.ipynb
│   └── 07_statistical_analysis.ipynb
│
├── src/
│   ├── load_to_sql.py        # ETL script to clean CSVs and push to MySQL
│   ├── feature_engineering.py# Script to calculate delays and create master table
│
├── streamlit/
│   ├── app.py                # Main Streamlit UI
│   ├── queries.py            # Cached SQL queries for the dashboard
│   └── utils.py              # UI styling, logos, and state mappings
│   └── database.py           # SQLAlchemy database connection helper
│
├── docs/
│   └── insights.md           # Key business findings and recommendations
│
├── .env                      # Database credentials (ignored in Git)
├── .gitignore                # Prevents sensitive data from being pushed
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation (this file)

Workflow & Setup

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/Cart2Insights_Pro.git
cd Cart_insights

2. Install Dependencies

pip install -r requirements.txt

3. Set Up the Database

Create a .env file in the root folder and add your MySQL credentials:

DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_NAME=cart2insights

4. Run the ETL Pipeline

# Step 4a: Create tables, clean the raw CSVs, and load into MySQL
python src/load_to_sql.py

# Step 4b: Calculate order values, delivery times, delays, and create the order_features table
python src/feature_engineering.py

5. Launch the Dashboard

streamlit run streamlit/app.py

Statistical Analysis & Key Findings
-----------------------------------

# We ran three statistical tests to validate business hypotheses. The complete code, visualizations, and outputs are located in notebooks/07_statistical_analysis.ipynb.

1. Delivery Delays Impact Customer Satisfaction (T-Test)
Method: Independent Two-Sample T-Test (Welch's)

Result: p-value < 0.05 (Significant).

Insight: Delayed orders average 2.27 stars, while on-time orders average 4.29 stars. There is a massive, statistically significant drop in customer satisfaction when delivery is delayed.

2. Spending Varies by Product Category (ANOVA)
Method: One-Way ANOVA

Result: p-value < 0.05 (Significant).

Insight: Order values differ significantly across categories. High-value categories (e.g., Computers) require different marketing and installment strategies compared to low-value categories (e.g., Bed & Bath).

3. Payment Methods Affect Order Status (Chi-Square)
Method: Chi-Square Test of Independence

Result: p-value < 0.05 (Significant).

Insight: Payment method and order status are associated. Boleto (bank slip) payments show higher cancellation rates compared to credit cards.

## Author
Keeruthika Devi V
Data Analytics Project, Auramart.





