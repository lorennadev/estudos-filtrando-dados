-- Escreva sua query SQL aqui
-- Query para selecionar todos os usuários criados nos últimos 30 dias
SELECT id, name, email, created_at
FROM users
WHERE created_at >= NOW() - INTERVAL '30 days';