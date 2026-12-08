# AUTOR: CAIO DE GODOY ARAÚJO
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

### Todos estão disponíveis na pasta de evidências!
