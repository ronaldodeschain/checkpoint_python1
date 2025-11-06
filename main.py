from fastapi import FastAPI, Query, HTTPException, status
import json # import para etapa 2
import sqlite3 # sqlite para etapa 3

from models import serie
''' Nivel 1
Neste desafio, você irá construir uma API para gerenciar um catálogo de séries 
de TV, onde será possível cadastrar, listar e buscar informações sobre séries de
forma simples e organizada.

Seu papel será implementar três funcionalidades principais da aplicação,
utilizando FastAPI, boas práticas de organização do código e persistência de
dados em arquivo .json.
'''
app = FastAPI()

# # Salvando os arquivos em Json para Etapa 2
# DB_FILE = "series_db.json"
# series_db = []


conexao = sqlite3.connect('series.db')
cursor = conexao.cursor()

cursor.execute('''
Create table if not exists series (
               titulo text primary key,
               genero text,
               ano_lancamento integer,
               temporadas integer
               )
''')
conexao.commit()
conexao.close()
# Etapa 2
# # Funções de persistência JSON
# def carregar_db():
#     """Carrega as séries do arquivo JSON para a lista em memória."""
#     global series_db
#     try:
#         with open(DB_FILE, "r", encoding="utf-8") as file:
#             series_db = json.load(file)
#     except (FileNotFoundError, json.JSONDecodeError):
#         '''
#         Se o arquivo não existir ou estiver vazio/corrompido, começa com uma
#         lista vazia.
#         ''' 
#         series_db = []

# def salvar_db():
#     """Salva a lista de séries em memória no arquivo JSON."""
#     with open(DB_FILE, "w", encoding="utf-8") as file:
#         json.dump(series_db, file, indent=4, ensure_ascii=False)

# @app.on_event("startup")
# def startup_event():
#     """Ao iniciar a aplicação, carrega os dados do banco de dados JSON."""
#     carregar_db()

@app.get("/")
def home():
    return {"mensagem": "Catálogo de Séries em construção"}

@app.post("/series", status_code=status.HTTP_201_CREATED)
def cadastrar_serie(nova_serie: serie):
    conn = None
    try:
        conn = sqlite3.connect('series.db')
        cursor = conn.cursor()

        # Verifica se o título já existe
        cursor.execute("SELECT titulo FROM series WHERE lower(titulo) = ?", (nova_serie.titulo.lower(),))
        if cursor.fetchone():
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail=f"Série com o título '{nova_serie.titulo}' já existe.")

        # Insere a nova série no banco de dados
        cursor.execute("INSERT INTO series (titulo, genero, ano_lancamento, temporadas) VALUES (?, ?, ?, ?)",
                       (nova_serie.titulo, nova_serie.genero, nova_serie.ano_lancamento, nova_serie.temporadas))
        conn.commit()

        return {
            "mensagem": f"Série '{nova_serie.titulo}' cadastrada com sucesso!",
            "serie": nova_serie.model_dump()
        }
    except HTTPException as e:
        if conn:
            conn.rollback() # Garante que nenhuma transação parcial seja salva
        raise e
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
                            detail=f"Erro interno ao cadastrar série: {e}")
    finally:
        if conn:
            conn.close()
    
"""Retorna a lista de todas as séries cadastradas.
Obs: Utilizando estilos de formatação na saída em localhost o arquivo fica mais 
legível.
Garante a leitura dos dados mais recentes"""
@app.get("/series")
def listar_series():
    conn = None
    try:
        conn = sqlite3.connect('series.db')
        conn.row_factory = sqlite3.Row # Permite acessar colunas por nome
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM series")
        series_data = cursor.fetchall()
        series_list = [dict(row) for row in series_data] # Converte para lista de dicionários
        return series_list
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Erro interno ao listar séries: {e}")
    finally:
        if conn:
            conn.close()

@app.get("/series/{titulo}")
def buscar_serie_por_titulo(titulo: str):
    conn = None
    try:
        conn = sqlite3.connect('series.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM series WHERE lower(titulo) = ?", (titulo.lower(),))
        serie_data = cursor.fetchone()

        if serie_data:
            return dict(serie_data)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail=f"Série com o título '{titulo}' não encontrada.")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=f"Erro interno ao buscar série: {e}")
    finally:
        if conn:
            conn.close()