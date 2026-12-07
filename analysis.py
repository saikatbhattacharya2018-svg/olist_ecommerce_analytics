import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD DATA
orders = pd.read_csv('data/olist_orders_dataset.csv')
customers = pd.read_csv('data/olist_customers_dataset.csv')
payments = pd.read_csv('data/olist_order_payments_dataset.csv')
items = pd.read_csv('data/olist_order_items_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')
reviews = pd.read_csv('data/olist_order_reviews_dataset.csv')
trans = pd.read_csv('data/product_category_name_translation.csv')

# CLEANING
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])
orders['order_delivered_customer_date'] = pd.to_datetime(orders['order_delivered_customer_date'])
orders['order_estimated_delivery_date'] = pd.to_datetime(orders['order_estimated_delivery_date'])
orders['delivery_days'] = (orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']).dt.days
orders['is_late'] = orders['order_delivered_customer_date'] > orders['order_estimated_delivery_date']

# MERGE
df = orders.merge(customers, on='customer_id')
df = df.merge(payments, on='order_id')
df = df.merge(items, on='order_id')
df = df.merge(products, on='product_id')
df = df.merge(trans, on='product_category_name', how='left')
df = df.merge(reviews[['order_id','review_score']], on='order_id', how='left')

# KPIs
print("Total Orders:", df['order_id'].nunique())
print("Total Revenue:", round(df['payment_value'].sum(), 2))
print("Avg Order Value:", round(df['payment_value'].mean(), 2))
print("Avg Delivery Days:", round(df['delivery_days'].mean(), 1))
print("Late Delivery %:", round(df['is_late'].mean()*100, 1))

# TOP STATES & CATEGORIES
state = df.groupby('customer_state')['payment_value'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 States:\n", state)
cat = df.groupby('product_category_name_english')['price'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Categories:\n", cat)
print("\nPayment Share:\n", df['payment_type'].value_counts(normalize=True)*100)

# CHART 1 - Top States
plt.figure(figsize=(10,5))
state.plot(kind='bar', color='teal')
plt.title('Top 10 States by Revenue - Olist Brazil')
plt.ylabel('Revenue (R$)')
plt.tight_layout()
plt.savefig('images/revenue_by_state.png')
plt.show()

# CHART 2 - Late Delivery vs Review
plt.figure(figsize=(8,4))
sns.boxplot(data=df, x='is_late', y='review_score')
plt.title('Late Delivery = Low Review Score')
plt.tight_layout()
plt.savefig('images/late_vs_review.png')
plt.show()
