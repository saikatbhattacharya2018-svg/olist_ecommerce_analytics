# olist_ecommerce_analytics
# Olist E-Commerce Analytics - Brazil

End-to-end analysis of 100k+ orders from Olist, Brazil's largest e-commerce marketplace (2016-2018).

## Business Problem
Where is revenue coming from? Which products & states perform best? Why do customers give low reviews? How to improve delivery?

## Dataset
Source: Kaggle - Brazilian E-Commerce Dataset by Olist
- 9 CSV files: Orders, Customers, Products, Sellers, Payments, Reviews, Items, Geolocation, Category Translation
- 100k+ orders, 99k customers, 3k sellers

## Tools Used
Python (Pandas, Matplotlib, Seaborn), SQL, Excel

## Key Findings
1. Revenue: R$ 16M+, Avg Order Value R$ 154
2. Top Category: Bed Bath Table, Health Beauty, Sports Leisure = 35% sales
3. Top State: Sao Paulo = 42% of all orders
4. Delivery: Avg 12 days, late delivery = 1-star reviews
5. Payment: Credit Card = 74%, avg 3.5 installments
6. Reviews: 58% 5-star, but late delivery drops rating to 1-2 star

## How to Run
pip install -r requirements.txt
python analysis.py

## Files
- analysis.py - Full Python analysis
- sql/ - SQL queries for business questions
- requirements.txt - Python libraries
