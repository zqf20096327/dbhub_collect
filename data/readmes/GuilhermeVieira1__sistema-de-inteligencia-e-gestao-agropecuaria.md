# 🌱 SIGA — Sistema de Inteligência e Gestão Agropecuária

Aplicação web fullstack desenvolvida para a disciplina de **Projeto de Banco de Dados** do curso de **Sistemas de Informação — Universidade Federal da Grande Dourados (UFGD)**.

O sistema permite o gerenciamento e a consulta relacional de dados inspirados no Censo Agropecuário, integrando estabelecimentos rurais, produtores responsáveis, municípios e condições legais em um banco de dados relacional normalizado até a **3ª Forma Normal (3FN)**.

---

## 🌐 Acesso Online (Deploy)

- **Aplicação Hospedada (Vercel):** [https://sistema-de-inteligencia-e-gestao-ag.vercel.app/](https://sistema-de-inteligencia-e-gestao-ag.vercel.app/)
- **Autenticação:** O sistema possui acesso direto sem necessidade de login/senha para facilitar a avaliação das operações CRUD.

---

## 🛠️ Tecnologias Utilizadas

- **Frontend & Backend (Fullstack):** [Next.js](https://nextjs.org/) (App Router, React, API Routes em JavaScript)
- **Estilização:** [Tailwind CSS](https://tailwindcss.com/)
- **ORM:** [Prisma ORM](https://www.prisma.io/) (v6)
- **Banco de Dados:** MySQL 8.0 (hospedado em nuvem via [TiDB Cloud Serverless](https://tidbcloud.com/))
- **Hospedagem:** [Vercel](https://vercel.com/)

---

## 🗄️ Arquitetura do Banco de Dados

O modelo relacional do **SIGA** é composto por **9 tabelas normalizadas (3FN)**, chaves primárias substitutas (`INT AUTO_INCREMENT`), domínios fechados mapeados com `ENUM`, índices secundários para otimização de busca e regras de integridade referencial (`ON DELETE CASCADE` e `ON DELETE RESTRICT`):

- `ESTABELECIMENTO_AGROPECUARIO` (Tabela central)
- `MUNICIPIO` (Relacionamento 1:N)
- `CONDICAO_LEGAL_PRODUTOR` (Relacionamento 1:N)
- `PRODUTOR` (Relacionamento 1:1 com restrição `UNIQUE`)
- `MAO_DE_OBRA` (Relacionamento 1:1 com restrição `UNIQUE`)
- `ATIVIDADE_PECUARIA` (Relacionamento 1:N)
- `ATIVIDADE_PRODUCAO_VEGETAL` (Relacionamento 1:N)
- `DESPESAS` (Relacionamento 1:N)
- `FINANCIAMENTOS` (Relacionamento 1:N)

> 📁 Os scripts SQL de criação da estrutura, carga de dados de teste (`script.sql`) e backup (`backup.sql`) encontram-se na pasta `/database` deste repositório.

---

## ⚙️ Funcionalidades Implementadas (CRUD Relacional)

O sistema implementa as quatro operações fundamentais envolvendo **4 tabelas relacionadas simultaneamente** (`ESTABELECIMENTO_AGROPECUARIO`, `MUNICIPIO`, `CONDICAO_LEGAL_PRODUTOR` e `PRODUTOR`):

- **Consultar (`GET /api/estabelecimentos`):** Listagem completa com `JOIN` entre as 4 tabelas, indicadores consolidados (total de estabelecimentos, área total mapeada e municípios) e filtro dinâmico por nome do estabelecimento ou município.
- **Inserir (`POST /api/estabelecimentos`):** Cadastro integrado de um novo estabelecimento agropecuário vinculado a um município, condição legal e ao seu respectivo produtor responsável (1:1).
- **Alterar (`PUT /api/estabelecimentos/[id]`):** Edição completa dos dados cadastrais, infraestrutura (energia, internet, DAP), vínculos de chave estrangeira e dados do produtor responsável.
- **Excluir (`DELETE /api/estabelecimentos/[id]`):** Remoção de estabelecimentos com propagação automática em cascata (`ON DELETE CASCADE`) para o produtor e demais registros dependentes.

---

## 🚀 Como Executar o Projeto Localmente

### Pré-requisitos
- [Node.js](https://nodejs.org/) (versão 18 ou superior)
- Uma instância **MySQL 8.0** (local ou em nuvem) com o script `database/script.sql` previamente executado

### Passo a passo

1. **Clone o repositório:**
    ```bash
    git clone https://github.com/SEU_USUARIO/siga.git
    cd siga
    ```

2. **Instale as dependências:**
    ```bash
    npm install
    ```

3. **Configure as variáveis de ambiente:**
    Crie um arquivo `.env` na raiz do projeto e adicione a string de conexão com o banco MySQL:
    ```env
    DATABASE_URL="mysql://USUARIO:SENHA@HOST:PORTA/siga?sslaccept=strict&connection_limit=5&pool_timeout=30"
    ```

4. **Gere o cliente do Prisma:**
    ```bash
    npx prisma generate
    ```

5. **Inicie o servidor de desenvolvimento:**
    ```bash
    npm run dev
    ```

6. **Acesse `http://localhost:3000` no navegador.**

---

## 📂 Estrutura de Pastas

```text
├── database/                     # Scripts SQL (script.sql e backup.sql)
├── prisma/
│   └── schema.prisma             # Mapeamento ORM das 9 tabelas do banco SIGA
├── src/
│   ├── app/
│   │   ├── api/
│   │   │   ├── auxiliares/       # Endpoint GET para Municípios e Condições Legais
│   │   │   └── estabelecimentos/ # Endpoints CRUD (GET, POST, PUT, DELETE)
│   │   ├── layout.js             # Layout base da aplicação
│   │   └── page.js               # Interface principal (Dashboard, Consulta e Modal CRUD)
│   └── lib/
│       └── prisma.js             # Instância singleton do Prisma Client
└── README.md
```

---

## 👨‍💻 Autor

**Guilherme Vieira Cardoso Barnabé**  
Acadêmico de Sistemas de Informação — UFGD (Dourados - MS, 2026)