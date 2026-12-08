<!-- Autor: Caio de Godoy Araújo -->
# API REST – Biblioteca

API em **Python + Flask + SQLite** com **Blueprints** e autenticação **JWT** (`flask-jwt-extended`).

## Como executar (VS Code)

```bash
python -m venv venv
venv\Scripts\activate          # Windows   |   source venv/bin/activate  (Linux/Mac)
pip install -r requirements.txt
python app.py
```
A API sobe em `http://127.0.0.1:5000`. O `biblioteca.db` e as tabelas são criados automaticamente na primeira execução.

**Administrador padrão (criado automaticamente):** `admin@biblioteca.com` / `admin123`

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Cria o app, configura JWT, registra Blueprints e trata erros globais |
| `database.py` | Conexão SQLite, criação das tabelas e admin inicial |
| `utils.py` | Respostas padronizadas, validações e decorator `admin_required` |
| `routes/autores.py` | CRUD de autores |
| `routes/livros.py` | CRUD de livros com JOIN em autores |
| `routes/auth.py` | `/cadastro`, `/login`, `/perfil` |

## Rotas

| Método | Rota | Acesso |
|---|---|---|
| POST | `/cadastro` | Público (sempre cria perfil `usuario`) |
| POST | `/login` | Público (retorna o JWT) |
| GET | `/perfil` | Token válido |
| GET/POST/PUT/DELETE | `/autores`, `/autores/<id>` | Público |
| GET | `/livros`, `/livros/<id>` | Público |
| POST/PUT/DELETE | `/livros`, `/livros/<id>` | **Somente administrador** |

Rotas protegidas usam o header `Authorization: Bearer <token>`.

## Padrão de resposta
```json
{ "sucesso": true, "mensagem": "...", "dados": { } }
{ "sucesso": false, "erro": "..." }
```
Códigos usados: 200, 201, 400 (validação), 401 (sem token/login inválido), 403 (sem permissão), 404, 409 (conflito).

## Roteiro de testes (Postman / Thunder Client)

| # | Requisição | Body (JSON) | Esperado |
|---|---|---|---|
| 1 | POST `/autores` | `{"nome":"Machado de Assis","nacionalidade":"Brasileira"}` | 201 |
| 2 | GET `/autores` | – | 200 |
| 3 | GET `/autores/1` | – | 200 |
| 4 | PUT `/autores/1` | `{"nome":"Machado de Assis","nacionalidade":"Brasil"}` | 200 |
| 5 | DELETE `/autores/<id sem livros>` | – | 200 (com livros: 409) |
| 6 | POST `/livros` (token admin) | `{"titulo":"Dom Casmurro","ano":1899,"autor_id":1}` | 201 |
| 7 | GET `/livros` | – | 200 com autor aninhado |
| 8 | PUT `/livros/1` (token admin) | `{"titulo":"Dom Casmurro","ano":1900,"autor_id":1}` | 200 |
| 9 | DELETE `/livros/1` (token admin) | – | 200 |
| 10 | POST `/cadastro` | `{"nome":"Ana","email":"ana@email.com","senha":"123456"}` | 201 |
| 11 | POST `/login` | `{"email":"ana@email.com","senha":"123456"}` | 200 + `access_token` |
| 12 | GET `/perfil` com token | – | 200 |
| 13 | GET `/perfil` sem token | – | 401 |
| 14 | POST `/livros` com token de `ana` | body do #6 | 403 |
| 15 | POST `/livros` com token do admin | body do #6 | 201 |
| 16 | GET `/livros/999` | – | 404 |
