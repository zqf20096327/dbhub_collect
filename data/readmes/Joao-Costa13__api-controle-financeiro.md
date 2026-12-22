# Controle Financeiro — API REST & Interface Web

Aplicação full-stack para gestão de finanças pessoais, permitindo registrar entradas e saídas, filtrar lançamentos por tipo ou categoria e acompanhar o saldo consolidado em tempo real.

**Aplicação no ar:** https://api-controle-financeiro.vercel.app

## Tecnologias Utilizadas

- **Back-end:** Node.js, Express, CORS, Dotenv
- **Banco de Dados:** MySQL (TiDB Cloud Serverless) com driver `mysql2` (queries parametrizadas e connection pool)
- **Front-end:** HTML5, CSS3, JavaScript (ES6+ com `Fetch API`)
- **Deploy:** Vercel (Serverless Functions + hospedagem estática)

## Funcionalidades

- Cadastro de transações (`entrada` e `saida`) com validação de campos e valores
- Cálculo automático de total de entradas, total de saídas e saldo atual via agregação SQL (`SUM` / `CASE`)
- Listagem ordenada por data com filtros por tipo (`entrada` ou `saida`) e categoria
- Edição e exclusão de lançamentos em tempo real

## Estrutura do Projeto

```text
api-controle-financeiro/
├── public/
│   ├── index.html       # Interface web
│   ├── style.css        # Estilização responsiva
│   └── app.js           # Consumo da API via Fetch
├── src/
│   ├── db.js            # Pool de conexão MySQL com SSL
│   ├── routes.js        # Endpoints REST e regras de validação
│   └── server.js        # Configuração do servidor Express
├── .env.example         # Modelo de variáveis de ambiente
├── package.json
└── vercel.json          # Configuração de rotas e build na Vercel
```

## Endpoints da API

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/transacoes` | Lista todas as transações (aceita `?tipo=` e `?categoria=`) |
| `GET` | `/transacoes/resumo` | Retorna `total_entradas`, `total_saidas` e `saldo` |
| `POST` | `/transacoes` | Cadastra uma nova transação |
| `PUT` | `/transacoes/:id` | Atualiza uma transação existente |
| `DELETE` | `/transacoes/:id` | Remove uma transação pelo ID |

## Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/Joao-Costa13/api-controle-financeiro.git](https://github.com/Joao-Costa13/api-controle-financeiro.git)
   cd api-controle-financeiro
   ```

2. **Instale as dependências:**
   ```bash
   npm install
   ```

3. **Configure as variáveis de ambiente:**
   Copie o arquivo `.env.example` para `.env` e preencha com as credenciais do seu banco MySQL:
   ```env
   DB_HOST=seu-host-mysql
   DB_PORT=4000
   DB_USER=seu-usuario
   DB_PASSWORD=sua-senha
   DB_NAME=controle_financeiro
   PORT=3000
   ```

4. **Crie a tabela no banco de dados:**
   ```sql
   CREATE DATABASE IF NOT EXISTS controle_financeiro;
   USE controle_financeiro;

   CREATE TABLE transacoes (
       id INT AUTO_INCREMENT PRIMARY KEY,
       descricao VARCHAR(120) NOT NULL,
       valor DECIMAL(10, 2) NOT NULL,
       tipo ENUM('entrada', 'saida') NOT NULL,
       categoria VARCHAR(50) NOT NULL,
       data_transacao DATE NOT NULL
   );
   ```

5. **Inicie o servidor:**
   ```bash
   node src/server.js
   ```
   Acesse `http://localhost:3000` no navegador.