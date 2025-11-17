-- Escreva sua query SQL aqui
-- Query para calcular o total de vendas por usuário
SELECT user_id, SUM(amount) as total_sales
FROM orders
GROUP BY user_id;