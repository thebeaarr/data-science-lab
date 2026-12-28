--- add the product information from "items" to every event in "customers".
--- Rules:
--- * no customers row may be lost -> left join
--- *no customers row may multiply -> items reducted to 1 row per product_id 
--- * no items value my be lost -> conflicting values kept in arrays

BEGIN;
DROP TABLE IF EXISTS customers_fused;

CREATE TABLE customers_fused AS
SELECT
	c.event_time,
	c.event_type,
	c.product_id,
	c.price,
	c.user_id,
	c.user_session,
	i.category_id,
	i.category_code,
	i.brand
FROM customers AS c
LEFT JOIN (
	SELECT
		product_id,
		array_agg(DISTINCT category_id)
			FILTER (WHERE category_id IS NOT NULL) AS category_id,
		MAX(category_code)	AS category_code,
		array_agg(DISTINCT brand)
			FILTER(WHERE brand IS NOT NULL)	AS brand
	FROM items
	GROUP BY product_id
) AS i
	ON c.product_id = i.product_id;

DROP TABLE customers;
ALTER TABLE customers_fused RENAME TO customers ;
COMMIT ;
