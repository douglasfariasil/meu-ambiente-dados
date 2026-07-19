from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import pandas as pd
from sqlalchemy import create_engine
import os


app = FastAPI(title="Data Insights API", version="1.0")

# Conexão com suporte explícito a UTF-8 nas configurações do driver
DB_URL = 'mysql+pymysql://root:rootsenha@db_analytics:3306/ecommerce_analytics'
engine = create_engine(DB_URL, connect_args={"charset": "utf8mb4"})


@app.get("/")
def read_root():
    return {"status": "Online", "message": "API de Análise de Dados Rodando!"}

@app.get("/dashboard", response_class=HTMLResponse)
def get_dashboard():
    # Caminho do arquivo dentro do container da API
    caminho_grafico = "/app/data/grafico_faturamento.html"

    if not os.path.exists(caminho_grafico):
        raise HTTPException(status_code=404, detail="O gráfico ainda não foi gerado pelo automação. Aguarde alguns segundos.")

    with open(caminho_grafico, "r", encoding="utf-8") as f:
        html_content = f.read()

    return html_content


@app.get("/api/v1/insights/faturamento")
def get_faturamento_insights():
    try:
        query = """
        SELECT 
            categoria, 
            SUM(quantidade) as total_itens,
            SUM(quantidade * valor_unitario) as faturamento_total
        FROM vendas
        GROUP BY categoria
        ORDER BY faturamento_total DESC;
        """
        # Executa a query analítica usando Pandas
        df = pd.read_sql(query, engine)
        
        # Converte o DataFrame do Pandas direto para o formato JSON que o FastAPI entrega
        return df.to_dict(orient="records")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/insights/pareto")
def get_pareto_insights():
    try:
        # Query avançada com Window Functions (CTEs)
        query_avancada = """
        WITH FaturamentoPorCategoria AS (
            SELECT
                categoria,
                SUM(quantidade * valor_unitario) as faturamento
            FROM vendas
            GROUP BY categoria
        ),
        Percentuais AS (
            SELECT 
                categoria,
                faturamento,
                (faturamento / (SELECT SUM(faturamento) FROM FaturamentoPorCategoria)) * 100 as percentual_do_total
            FROM FaturamentoPorCategoria
        )
        SELECT 
            categoria,
            faturamento,
            ROUND(percentual_do_total, 2) as percentual_vendas,
            ROUND(SUM(percentual_do_total) OVER (ORDER BY faturamento DESC), 2) as percentual_acumulado
        FROM Percentuais
        ORDER BY faturamento DESC;
        """

        df = pd.read_sql(query_avancada, engine)
        return df.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
