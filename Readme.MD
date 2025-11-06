# Catálogo de Séries API

## Sumário

Este projeto consiste na criação de uma API REST para gerenciar um catálogo de séries de TV, utilizando o framework Python FastAPI. A aplicação permite cadastrar, listar e buscar séries, garantindo a integridade e a persistência dos dados.

O desenvolvimento foi dividido em etapas evolutivas:
1.  **Estrutura Inicial:** Criação da estrutura básica da API com FastAPI.
2.  **Persistência em JSON:** Implementação de rotas para salvar e carregar os dados de um arquivo `series_db.json`, garantindo que as informações não fossem perdidas ao reiniciar o servidor.
3.  **Migração para Banco de Dados:** Evolução do sistema para utilizar um banco de dados SQLite (`series.db`), proporcionando uma solução de armazenamento mais robusta e escalável.

---

## Tecnologias Utilizadas

*   **FastAPI:** Framework web moderno e de alta performance para construção de APIs com Python.
*   **Pydantic:** Utilizado para validação de dados, garantindo que as informações recebidas pela API estejam no formato correto.
*   **SQLite:** Sistema de gerenciamento de banco de dados relacional contido em uma biblioteca C, utilizado para a persistência final dos dados.
*   **Uvicorn:** Servidor ASGI (Asynchronous Server Gateway Interface) para executar a aplicação FastAPI.

---

## Atores

*   **Usuário da API (Desenvolvedor):** O principal ator do sistema. Pode ser um desenvolvedor, um sistema front-end ou outra aplicação que consome os endpoints da API para gerenciar o catálogo de séries.

---

## Casos de Uso

### 1. Cadastrar uma Nova Série

*   **Ator:** Usuário da API.
*   **Descrição:** O usuário envia os dados de uma nova série para que seja armazenada de forma persistente no sistema.
*   **Pré-condições:** O banco de dados deve estar acessível.
*   **Fluxo Básico:**
    1.  O usuário envia uma requisição `POST` para `/series` com os dados da série (título, gênero, ano de lançamento, temporadas) no corpo da requisição.
    2.  O sistema valida os dados recebidos (tipos, regras de negócio como ano > 1900).
    3.  O sistema verifica se já existe uma série com o mesmo título.
    4.  O sistema armazena a nova série no banco de dados SQLite.
    5.  O sistema retorna uma mensagem de sucesso com o status `201 Created`.
*   **Pós-condição (Sucesso):** A série é permanentemente armazenada no banco de dados.
*   **Fluxos Alternativos (Erros do Usuário):**
    *   Se os dados forem inválidos (ex: ano < 1900), o sistema retorna um erro `422 Unprocessable Entity`.
    *   Se o título já existir, o sistema retorna um erro `409 Conflict`.
*   **Fluxo de Exceção (Erros de Sistema):**
    *   Se ocorrer uma falha de comunicação com o banco de dados, o sistema retorna um erro `500 Internal Server Error`.

### 2. Listar Todas as Séries

*   **Ator:** Usuário da API.
*   **Descrição:** O usuário solicita a lista completa de séries cadastradas.
*   **Pré-condições:** O banco de dados deve estar acessível.
*   **Fluxo Básico:**
    1.  O usuário envia uma requisição `GET` para `/series`.
    2.  O sistema consulta o banco de dados.
    3.  O sistema retorna uma lista com todas as séries encontradas e o status `200 OK`. Se não houver séries, retorna uma lista vazia `[]`.
*   **Pós-condição (Sucesso):** O estado do sistema permanece inalterado.
*   **Fluxo de Exceção (Erros de Sistema):**
    *   Se ocorrer uma falha de comunicação com o banco de dados, o sistema retorna um erro `500 Internal Server Error`.

### 3. Buscar uma Série por Título

*   **Ator:** Usuário da API.
*   **Descrição:** O usuário busca por uma série específica usando seu título.
*   **Pré-condições:** O banco de dados deve estar acessível.
*   **Fluxo Básico:**
    1.  O usuário envia uma requisição `GET` para `/series/{titulo}`, onde `{titulo}` é o nome da série desejada.
    2.  O sistema busca no banco de dados por uma série com o título correspondente (a busca não diferencia maiúsculas de minúsculas).
    3.  O sistema retorna os dados da série encontrada com o status `200 OK`.
*   **Pós-condição (Sucesso):** O estado do sistema permanece inalterado.
*   **Fluxo Alternativo (Não Encontrado):**
    *   Se nenhuma série for encontrada, o sistema retorna um erro `404 Not Found`.
*   **Fluxo de Exceção (Erros de Sistema):**
    *   Se ocorrer uma falha de comunicação com o banco de dados, o sistema retorna um erro `500 Internal Server Error`.

---

## Rotas da API

A seguir estão detalhadas as rotas implementadas no projeto.

### 1. Rota Principal

*   **Endpoint:** `GET /`
*   **Descrição:** Rota de boas-vindas da API.
*   **Resposta de Sucesso (200 OK):**
    ```json
    {
      "mensagem": "Catálogo de Séries em construção"
    }
    ```

### 2. Cadastrar Nova Série

*   **Endpoint:** `POST /series`
*   **Descrição:** Cadastra uma nova série no banco de dados. O corpo da requisição deve ser um JSON com os dados da série. A API valida os dados (ano de lançamento e número de temporadas) e verifica se já existe uma série com o mesmo título antes de salvar.
*   **Corpo da Requisição:**
    ```json
    {
      "titulo": "Breaking Bad",
      "genero": "Drama",
      "ano_lancamento": 2008,
      "temporadas": 5
    }
    ```
*   **Resposta de Sucesso (201 Created):** Retorna uma mensagem de sucesso e os dados da série cadastrada.
*   **Respostas de Erro:**
    *   `409 Conflict`: Se uma série com o mesmo título já existir.
    *   `422 Unprocessable Entity`: Se os dados enviados forem inválidos (ex: `ano_lancamento` < 1900).

### 3. Listar Todas as Séries

*   **Endpoint:** `GET /series`
*   **Descrição:** Retorna uma lista com todas as séries cadastradas no banco de dados.
*   **Resposta de Sucesso (200 OK):** Uma lista de objetos JSON, onde cada objeto representa uma série.
    ```json
    [
      { "titulo": "Batman", "genero": "Aventura", "ano_lancamento": 1975, "temporadas": 5 },
      { "titulo": "Shurato", "genero": "Aventura", "ano_lancamento": 1990, "temporadas": 3 }
    ]
    ```

### 4. Buscar Série por Título

*   **Endpoint:** `GET /series/{titulo}`
*   **Descrição:** Busca e retorna os dados de uma série específica pelo seu título, que é passado como um parâmetro na URL. A busca não diferencia maiúsculas de minúsculas.
*   **Exemplo de Uso:** `http://127.0.0.1:8000/series/Batman`
*   **Resposta de Sucesso (200 OK):** Retorna os dados da série encontrada.
*   **Resposta de Erro:**
    *   `404 Not Found`: Se nenhuma série com o título especificado for encontrada.
