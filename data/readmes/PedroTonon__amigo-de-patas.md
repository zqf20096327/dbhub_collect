# Amigo de Patas

Sistema web de gestão e adoção de animais, desenvolvido como projeto extensionista do curso de Ciência da Computação da Pontifícia Universidade Católica de São Paulo (PUC-SP).

A proposta visa aproximar organizações de proteção animal e pessoas interessadas na adoção, disponibilizando um catálogo digital de animais e simplificando o registro das adoções. A versão atual é uma demonstração acadêmica, sem efetivação de adoções reais.

**Demonstração online:** [Acesse o Amigo de Patas](https://amigo-de-patas.onrender.com)

> A aplicação é demonstrativa. Utilize somente dados fictícios ao testar o fluxo de adoção.

![Catálogo de animais disponíveis para adoção, com opções de busca e filtros](docs/screenshots/catalogo-animais.webp)

## Funcionalidades

- Visualização dos animais disponíveis para adoção.
- Pesquisa por nome e filtros por espécie, sexo, porte e idade máxima.
- Consulta das informações detalhadas de cada animal.
- Registro de adoção com nome e CPF do adotante, sem necessidade de criar uma conta.
- Reutilização do cadastro do adotante quando o CPF já está registrado.
- Atualização automática do status do animal após a adoção.
- Cadastro de novos animais em área administrativa autenticada.

## Demonstração do sistema

### Detalhes do animal

A página apresenta a foto, as características do animal e a opção para iniciar uma adoção.

![Detalhes do animal Bob, com foto, características e botão para adoção](docs/screenshots/detalhes-animal.webp)

<details>
<summary><strong>Ver página inicial</strong></summary>

A entrada do sistema apresenta o projeto e direciona o visitante ao catálogo de animais.

![Página inicial do Amigo de Patas](docs/screenshots/pagina-inicial.webp)

</details>

<details>
<summary><strong>Ver formulário e confirmação de adoção</strong></summary>

O formulário permite registrar uma adoção demonstrativa sem criar uma conta. Informe exclusivamente dados fictícios.

![Formulário de solicitação de adoção](docs/screenshots/formulario-adocao.webp)

Após o registro, o sistema apresenta uma mensagem de confirmação. A captura abaixo mostra um exemplo de adoção registrada.

![Tela de confirmação de uma adoção demonstrativa](docs/screenshots/confirmacao-adocao.webp)

</details>

<details>
<summary><strong>Ver cadastro administrativo de animais</strong></summary>

A área administrativa, protegida por autenticação, permite cadastrar animais com seus dados e uma foto opcional.

![Formulário administrativo de cadastro de animais](docs/screenshots/cadastro-animal.webp)

</details>

## Tecnologias

| Camada | Tecnologias |
| --- | --- |
| Front-end | HTML5, CSS3 e Thymeleaf |
| Back-end | Java 21, Spring Boot, Spring MVC |
| Persistência | Spring JDBC, JdbcTemplate e MySQL |
| Segurança | Spring Security e BCrypt |
| Banco de dados em nuvem | TiDB Cloud |
| Build e deploy | Maven, Docker e Render |
| Versionamento | Git e GitHub |

## Arquitetura

A aplicação adota o padrão MVC com renderização de páginas no servidor e organização em camadas.

```mermaid
flowchart LR
    U[Navegador] <-->|HTTP / HTTPS| C[Controller]
    C --> S[Service]
    S --> R[Repository]
    R <-->|JDBC| B[(MySQL / TiDB)]
    C --> T[Thymeleaf]
    T -->|HTML| U
```

- **Controller:** recebe requisições HTTP e encaminha dados para as páginas.
- **Service:** concentra as regras de negócio, incluindo o registro transacional de adoções.
- **Repository:** realiza as operações SQL com o banco de dados.
- **Model:** representa as entidades do domínio.
- **Templates:** páginas HTML renderizadas pelo Thymeleaf.
- **Config:** configura a autenticação e autorização da área administrativa.

## Modelo de dados

```mermaid
erDiagram
    ANIMAL ||--o| ADOCAO : possui
    ADOTANTE ||--o{ ADOCAO : realiza

    ANIMAL {
        int id_animal PK
        varchar nome
        varchar especie
        varchar sexo
        int idade
        varchar porte
        text descricao
        varchar foto
        varchar status
    }

    ADOTANTE {
        int id_adotante PK
        varchar nome
        char cpf UK
    }

    ADOCAO {
        int id_adocao PK
        int id_animal FK,UK
        int id_adotante FK
        date data_adocao
    }
```

Um adotante pode registrar várias adoções, mas cada animal pode ter, no máximo, um registro de adoção. A transação de adoção mantém a gravação do registro e a atualização do status do animal na mesma operação.

## Como executar localmente

### Pré-requisitos

- JDK 21
- MySQL em execução
- Git

O Maven Wrapper está incluído no projeto, portanto não é necessário instalar o Maven separadamente.

### 1. Clonar o repositório

```bash
git clone https://github.com/PedroTonon/amigo-de-patas.git
cd amigo-de-patas
```

### 2. Configurar o banco de dados

Execute o script [database/schema.sql](database/schema.sql) no MySQL Workbench ou em outro cliente MySQL.

Opcionalmente, execute [database/seed.sql](database/seed.sql) para inserir nove animais fictícios, dois adotantes e três adoções de exemplo em um banco vazio. O script não altera uma base já preenchida. As fotos são opcionais e ficam vazias no conjunto de exemplo.

### 3. Configurar as variáveis de ambiente

As variáveis abaixo devem ser definidas no terminal que executará a aplicação. Substitua os valores ilustrativos pelas suas configurações locais. Não envie credenciais ao GitHub.

| Variável | Finalidade |
| --- | --- |
| `DB_URL` | URL JDBC do banco de dados |
| `DB_USERNAME` | Usuário do banco |
| `DB_PASSWORD` | Senha do banco |
| `ADMIN_USERNAME` | Usuário da área administrativa |
| `ADMIN_PASSWORD` | Senha da área administrativa |
| `PORT` | Porta HTTP da aplicação (padrão: 8080) |

**Windows (PowerShell)**

```powershell
$env:DB_URL="jdbc:mysql://localhost:3306/sistema_adocao"
$env:DB_USERNAME="root"
$env:DB_PASSWORD="SUA_SENHA_LOCAL"
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PASSWORD="SUA_SENHA_ADMINISTRATIVA"
.\mvnw.cmd spring-boot:run
```

**Linux e macOS (Bash)**

```bash
export DB_URL="jdbc:mysql://localhost:3306/sistema_adocao"
export DB_USERNAME="root"
export DB_PASSWORD="SUA_SENHA_LOCAL"
export ADMIN_USERNAME="admin"
export ADMIN_PASSWORD="SUA_SENHA_ADMINISTRATIVA"
bash ./mvnw spring-boot:run
```

### 4. Acessar a aplicação

- Página inicial: [http://localhost:8080](http://localhost:8080)
- Área administrativa: [http://localhost:8080/animais/cadastro](http://localhost:8080/animais/cadastro)

Para entrar na área administrativa, utilize as credenciais definidas nas variáveis de ambiente.

## Estrutura do repositório

```text
amigo-de-patas/
├── database/
│   ├── schema.sql
│   └── seed.sql
├── docs/
│   └── screenshots/
├── src/
│   ├── main/
│   │   ├── java/com/projeto/adocao/
│   │   │   ├── config/
│   │   │   ├── controller/
│   │   │   ├── model/
│   │   │   ├── repository/
│   │   │   └── service/
│   │   └── resources/
│   │       ├── static/
│   │       ├── templates/
│   │       └── application.properties
│   └── test/
├── Dockerfile
├── mvnw
├── mvnw.cmd
├── pom.xml
└── README.md
```

## Segurança e privacidade

O projeto utiliza consultas parametrizadas, validação de formulários, autenticação administrativa e senhas de configuração fornecidas por variáveis de ambiente. As adoções são registradas em transações e o CPF possui restrição de unicidade no banco.

A aplicação é um protótipo acadêmico: utilize somente informações fictícias para os testes. A adoção real de um animal exige avaliação e procedimentos próprios de uma organização de proteção animal.

## Deploy

O repositório contém um Dockerfile de múltiplas etapas para compilação com Maven e execução com Java 21. A implantação foi realizada com Render, utilizando uma instância do TiDB Cloud compatível com o protocolo MySQL.

A configuração da hospedagem é feita por variáveis de ambiente, sem incluir as credenciais no código-fonte.

## Contexto acadêmico

O projeto integra conhecimentos de Computação e Sociedade, Laboratório de Banco de Dados, Laboratório de Projetos de Software e Projeto de Protocolo de Redes, abrangendo impacto social, modelagem relacional, desenvolvimento incremental e arquitetura cliente-servidor em nuvem.

Desenvolvido em equipe na PUC-SP.
