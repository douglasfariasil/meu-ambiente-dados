CREATE DATABASE IF NOT EXISTS ecommerce_analytics;

USE ecommerce_analytics;

-- Criar a tabela de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    estado CHAR(2),
    data_cadastro DATE
);


-- Criar a tabela de Vendas (Atualizada com cliente_id)
CREATE TABLE IF NOT EXISTS vendas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT,
    produto VARCHAR(100),
    categoria VARCHAR(50),
    quantidade INT,
    valor_unitario DECIMAL(10,2),
    data_venda DATE
);


-- Inserir dados de teste de Clientes
INSERT INTO clientes (nome, estado, data_cadastro) VALUES
('Douglas Silva', 'SP', '2026-01-01'),
('Ana Costa', 'RJ', '2026-01-02'),
('Carlos Souza', 'MG', '2026-01-03'),
('Juliana Lima', 'SP', '2026-01-05');


-- Inserir dados de teste de Vendas associados aos clientes
INSERT INTO vendas (cliente_id, produto, categoria, quantidade, valor_unitario, data_venda) VALUES
(1, 'Notebook Pro', 'Eletrônicos', 2, 4500.00, '2026-01-10'),
(2, 'Smartphone X', 'Eletrônicos', 5, 2500.00, '2026-01-11'),
(1, 'Cadeira Ergonômica', 'Móveis', 10, 850.00, '2026-01-12'),
(3, 'Mouse Sem Fio', 'Eletrônicos', 15, 120.00, '2026-01-12'),
(4, 'Mesa Digitalizadora', 'Eletrônicos', 3, 600.00, '2026-01-13'),
(2, 'Cafeteira Express', 'Eletrodomésticos', 4, 350.00, '2026-01-14');
