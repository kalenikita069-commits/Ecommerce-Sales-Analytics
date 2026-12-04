SELECT COUNT(*) as total_orders FROM orders;

SELECT SUM("Net_Amount") as total_sales FROM orders;

SELECT "Product",SUM("Net_Amount") as sales  FROM orders GROUP BY "Product" ORDER BY sales DESC;

SELECT "City",SUM("Net_Amount") as sales FROM orders GROUP BY "City" ORDER BY sales DESC;

SELECT "Month",SUM("Net_Amount") as sales FROM orders GROUP BY "Month";

SELECT "Product",SUM("Profit") as profit FROM orders GROUP BY "Product" ORDER BY profit DESC;

SELECT "Payment_Mode", COUNT(*) as total_orders FROM orders GROUP BY "Payment_Mode";

SELECT * FROM orders WHERE "Order_Status"='Cancelled';

SELECT * FROM orders;