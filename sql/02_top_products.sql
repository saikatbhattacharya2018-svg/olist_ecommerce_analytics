SELECT 
  t.product_category_name_english AS category,
  COUNT(i.order_id) AS total_sold,
  ROUND(SUM(i.price), 2) AS revenue
FROM olist_order_items_dataset i
JOIN olist_products_dataset pr 
  ON i.product_id = pr.product_id
JOIN product_category_name_translation t 
  ON pr.product_category_name = t.product_category_name
GROUP BY category
ORDER BY revenue DESC
LIMIT 10;
