# import de libs
import yfinance as yf
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
import os

# import variaveis de ambiente
load_dotenv()
commodities = ['CL=F','GC=F', 'SI=F']

DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
DB_USER = os.getenv('DB_USER')
DB_PASS = os.getenv('DB_PASS')
DB_SCHEMA = os.getenv('DB_SCHEMA')

DB_URL = f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}'


engine = create_engine(DB_URL)

def buscar_dados_commodities(simbolo, periodo='5y', intervalo='1d'):
    ticker = yf.Ticker(simbolo)
    dados = ticker.history(period=periodo, interval=intervalo)[['Close']]
    dados['simbolo'] = simbolo
    return dados

def buscar_todos_dados_commodities(commodities):
    todos_dados = []

    for simbolo in commodities:
        dados = buscar_dados_commodities(simbolo)
        todos_dados.append(dados)
    
    return pd.concat(todos_dados)
    
def salvar_no_postgres(df, schema='public'):
    df.to_sql('commodities', engine, schema=schema, if_exists='append', index=True, index_label='Date' )
    
if __name__ == '__main__':
    dados_concatenados = buscar_todos_dados_commodities(commodities)
    salvar_no_postgres(dados_concatenados, schema='public')
# pegar a cotacao dos meus ativos


# concatenar os meus ativos (1..2..3) -> (1)

