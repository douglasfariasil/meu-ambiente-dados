# 📊 Plataforma Avançada de Analytics e Pipeline de Dados com Docker

Este projeto simula um ambiente corporativo real de **Engenharia e Análise de Dados**. Ele extrai dados de um banco de produção relacional, processa métricas complexas de negócio através do Python/Pandas e expõe os resultados de duas formas: através de uma API de alta performance e um Dashboard visual automatizado.

## 🛠️ Tecnologias Utilizadas
* **Banco de Dados:** MySQL 8.0 (Executado de forma isolada no Docker)
* **Processamento e Análise:** Python, Pandas, SQLAlchemy e Jupyter Lab
* **Disponibilização (API):** FastAPI e Uvicorn
* **Visualização de Dados:** Plotly (Gráficos interativos exportados para HTML)
* **Orquestração:** Biblioteca Schedule para execuções automáticas a cada 30s
* **Infraestrutura:** Docker e Docker Compose para isolamento total do ambiente

## 🏗️ Arquitetura do Ecossistema
Todo o ambiente roda encapsulado em containers Docker dentro de uma rede virtual própria (`data-network`):
1. `db_analytics`: Banco MySQL populado automaticamente na inicialização.
2. `jupyter-analytics`: Ambiente de desenvolvimento analítico para testes rápidos de Ciência de Dados.
3. `api-analytics`: API FastAPI que expõe queries analíticas (como Curva ABC/Pareto com *Window Functions*) em formato JSON.
4. `pipeline-automacao`: Script orquestrador que roda em segundo plano atualizando os gráficos caso novos dados entrem no banco.

## 🚀 Como Executar o Projeto

1. Certifique-se de ter o **Docker** e o **Docker Compose** instalados na sua máquina.
2. Clone este repositório e navegue até a pasta raiz.
3. Execute o comando para subir todo o ecossistema em segundo plano:
   ```bash
   docker compose up -d
   ```

## 🔗 Endpoints e Acessos Disponíveis
* **Dashboard Visual:** [http://localhost:8000/dashboard](http://localhost:8000/dashboard)
* **Documentação da API (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)
* **Ambiente Jupyter:** [http://localhost:8888](http://localhost:8888) (Token de acesso configurado no docker-compose)
