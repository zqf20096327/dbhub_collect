# API REST em C com SQLite e JSON | REST API in C with SQLite and JSON

## 🇧🇷 Português

### Sobre o projeto

API REST escrita em C para gerenciamento de clientes. Utiliza SQLite para persistência, cJSON para interpretar e gerar JSON e GNU libmicrohttpd para disponibilizar os endpoints HTTP.

### Funcionalidades

- Criar, listar, consultar, atualizar e excluir clientes (CRUD).
- Banco SQLite criado automaticamente em `data/clients.db`.
- Validação básica de nome e e-mail.
- E-mail único; duplicatas retornam HTTP `409`.
- Respostas JSON com códigos HTTP apropriados.
- Limite de 16 KiB para o corpo da requisição.
- Endpoint de saúde em `/api/health`.
- Consultas SQL parametrizadas.

### Tecnologias

- C (GCC)
- SQLite
- cJSON
- GNU libmicrohttpd
- HTTP, JSON e Linux

### Requisitos e instalação

Em Ubuntu/Debian, instale as dependências:

```bash
sudo apt update
sudo apt install build-essential libmicrohttpd-dev libsqlite3-dev libcjson-dev curl
```

Na raiz do projeto, crie o diretório do banco e compile:

```bash
mkdir -p data
gcc -Wall -Wextra -Wpedantic -std=c11 main.c -o api-server -lmicrohttpd -lsqlite3 -lcjson
```

Execute:

```bash
./api-server
```

A API ficará disponível em `http://localhost:8080`. Pressione Enter no terminal do servidor para encerrá-lo. O banco será criado automaticamente em `data/clients.db`.

### Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/health` | Verifica se a API está ativa |
| GET | `/api/clients` | Lista todos os clientes |
| GET | `/api/clients/{id}` | Consulta um cliente por ID |
| POST | `/api/clients` | Cadastra um cliente |
| PUT | `/api/clients/{id}` | Atualiza um cliente |
| DELETE | `/api/clients/{id}` | Exclui um cliente |

### Exemplos de uso

Verificar a API:

```bash
curl http://localhost:8080/api/health
```

Criar um cliente:

```bash
curl -i -X POST http://localhost:8080/api/clients \
  -H 'Content-Type: application/json' \
  -d '{"name":"Ana Silva","email":"ana@example.com"}'
```

Listar clientes:

```bash
curl http://localhost:8080/api/clients
```

Consultar o cliente de ID 1:

```bash
curl http://localhost:8080/api/clients/1
```

Atualizar o cliente de ID 1:

```bash
curl -i -X PUT http://localhost:8080/api/clients/1 \
  -H 'Content-Type: application/json' \
  -d '{"name":"Ana Souza","email":"ana.souza@example.com"}'
```

Excluir o cliente de ID 1:

```bash
curl -i -X DELETE http://localhost:8080/api/clients/1
```

### Formato de resposta

Exemplo ilustrativo de resposta de listagem:

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Ana Silva",
      "email": "ana@example.com",
      "created_at": "2026-10-22 12:00:00"
    }
  ]
}
```

### Estrutura do projeto

```text
api-rest-c-sqlite-json/
├── data/
│   └── .gitkeep
├── main.c
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Segurança

Este projeto é voltado para aprendizado e execução local. Antes de usá-lo em produção, implemente autenticação e autorização, HTTPS, limitação de requisições, logs e configuração de CORS restritiva. O exemplo permite qualquer origem por CORS; não exponha o serviço publicamente sem revisar as configurações de rede e segurança.

---

## 🇺🇸 English

### About the project

A REST API written in C for client management. It uses SQLite for persistence, cJSON to parse and generate JSON, and GNU libmicrohttpd to provide HTTP endpoints.

### Features

- Create, list, retrieve, update, and delete clients (CRUD).
- SQLite database automatically created at `data/clients.db`.
- Basic name and email validation.
- Unique email addresses; duplicates return HTTP `409`.
- JSON responses with appropriate HTTP status codes.
- 16 KiB request-body limit.
- Health endpoint at `/api/health`.
- Parameterized SQL statements.

### Technologies

- C (GCC)
- SQLite
- cJSON
- GNU libmicrohttpd
- HTTP, JSON, and Linux

### Requirements and installation

On Ubuntu/Debian, install the dependencies:

```bash
sudo apt update
sudo apt install build-essential libmicrohttpd-dev libsqlite3-dev libcjson-dev curl
```

From the project root, create the database directory and compile:

```bash
mkdir -p data
gcc -Wall -Wextra -Wpedantic -std=c11 main.c -o api-server -lmicrohttpd -lsqlite3 -lcjson
```

Run the server:

```bash
./api-server
```

The API will be available at `http://localhost:8080`. Press Enter in the server terminal to stop it. The database is automatically created at `data/clients.db`.

### Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks whether the API is running |
| GET | `/api/clients` | Lists all clients |
| GET | `/api/clients/{id}` | Retrieves a client by ID |
| POST | `/api/clients` | Creates a client |
| PUT | `/api/clients/{id}` | Updates a client |
| DELETE | `/api/clients/{id}` | Deletes a client |

### Usage examples

Check API health:

```bash
curl http://localhost:8080/api/health
```

Create a client:

```bash
curl -i -X POST http://localhost:8080/api/clients \
  -H 'Content-Type: application/json' \
  -d '{"name":"Ana Silva","email":"ana@example.com"}'
```

List clients:

```bash
curl http://localhost:8080/api/clients
```

Retrieve client ID 1:

```bash
curl http://localhost:8080/api/clients/1
```

Update client ID 1:

```bash
curl -i -X PUT http://localhost:8080/api/clients/1 \
  -H 'Content-Type: application/json' \
  -d '{"name":"Ana Souza","email":"ana.souza@example.com"}'
```

Delete client ID 1:

```bash
curl -i -X DELETE http://localhost:8080/api/clients/1
```

### Example response

Illustrative list response:

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Ana Silva",
      "email": "ana@example.com",
      "created_at": "2026-10-22 12:00:00"
    }
  ]
}
```

### Project structure

```text
api-rest-c-sqlite-json/
├── data/
│   └── .gitkeep
├── main.c
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Security

This project is intended for learning and local development. Before production use, add authentication and authorization, HTTPS, rate limiting, logging, and a restrictive CORS policy. This example allows any origin through CORS; review network and security settings before exposing the service publicly.
