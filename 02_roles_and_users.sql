-- Создание ролей
CREATE ROLE admin_role;
CREATE ROLE manager_role;
CREATE ROLE customer_role;

-- Создание пользователей
CREATE USER admin_user WITH PASSWORD 'admin123';
CREATE USER manager_user WITH PASSWORD 'manager123';
CREATE USER customer_user WITH PASSWORD 'customer123';

-- Назначение ролей
GRANT admin_role TO admin_user;
GRANT manager_role TO manager_user;
GRANT customer_role TO customer_user;

-- Права доступа
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO admin_role;

GRANT SELECT, INSERT, UPDATE ON products TO manager_role;
GRANT SELECT ON products TO customer_role;

GRANT SELECT, INSERT ON orders TO customer_role;