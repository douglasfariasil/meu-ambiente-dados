import os
import time
import schedule
import pandas as pd
import plotly.express as px 
from sqlalchemy import create_engine


# Defina a string de conexão diretamente aqui, sem importar de outra pasta:
DB_URL = 'mysql+pymysql://root:rootsenha@db_analytics:3306/ecommerce_analytics'
engine = create_engine(DB_URL, connect_args={"charset": "utf8mb4"})

# Caminho onde o HTML interativo será salvo dentro do container
CAMINHO_DESTINO_HTML = "/app/data/grafico_faturamento.html"


def executar_pipeline():
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Iniciando o pipeline de dados...")

    try:
        # 1. Extração dos dados via SQL Avançado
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

        # 2. Geração do gráfico interativo com Plotly
        fig = px.bar(
             df, 
            x='categoria', 
            y='faturamento',
            text='faturamento',
            title='Faturamento Total por Categoria de Produto (Atualizado Automaticamente)',
            labels={'categoria': 'Categoria', 'faturamento': 'Faturamento (R$)'},
            color='categoria',
            template='plotly_dark'
        )
        fig.update_traces(texttemplate='R$ %{text:,.2f}', textposition='outside')
        fig.update_layout(yaxis_tickprefix='R$ ', yaxis_tickformat=',.2f')
        
        # 3. Escrita do arquivo HTML físico
        fig.write_html(CAMINHO_DESTINO_HTML)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Pipeline executado com sucesso! Gráfico HTML atualizado.")
        
    except Exception as e:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ERRO no pipeline: {str(e)}")

# ---  ORQUESTRADOR DE TEMPO ---
# Executa o pipeline imediatamente ao iniciar o acript
executar_pipeline()


# Agenda para rodar a cada 30 segundos (ótimo para testarmos agora!)
schedule.every(30).seconds.do(executar_pipeline)

print("Orquestrador de dados ativado. Monitorando o banco a cada 30 segundos...")
while True:
    schedule.run_pending()
    time.sleep(1)
