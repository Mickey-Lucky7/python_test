SELECT * FROM products;
-- products
-------------------------
-- id | name   | price | qty
-------------------------
-- 1  | apple  | 120   | 3
-- 2  | banana | 80    | 5
-- 3  | orange | 150   | 2
SELECT name, price FROM products;

SELECT * FROM products
WHERE price >= 100;

SELECT * FROM products
ORDER BY price DESC;
LIMIT 2;
