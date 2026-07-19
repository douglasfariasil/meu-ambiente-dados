CREATE DATABASE IF NOT EXISTS ecommerce_analytics;
USE ecommerce_analytics;

CREATE TABLE IF NOT EXISTS vendas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto VARCHAR(100),
    categoria VARCHAR(50),
    quantidade INT,
    valor_unitario DECIMAL(10,2),
    data_venda DATE
);

INSERT INTO vendas (produto, categoria, quantidade, valor_unitario, data_venda)
VALUES
('Notebook Pro', 'Eletrônicos', 2, 4500.00, '2026-01-10'),
('Smartphone X', 'Eletrônicos', 5, 2500.00, '2026-01-11'),
('Cadeira Ergonômica', 'Móveis', 10, 850.00, '2026-01-12'),
('Mouse Sem Fio', 'Eletrônicos', 15, 120.00, '2026-01-12'),
('Mesa Digitalizadora', 'Eletrônicos', 3, 600.00, '2026-01-13'),
('Cafeteira Express', 'Eletrodomésticos', 4, 350.00, '2026-01-14');
