![Logo](./.github/assets/logo_uabjoteca.png)

![Java versão](https://img.shields.io/badge/Java-17%2B-orange?logo=openjdk&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-%2307405e.svg?logo=sqlite&logoColor=white) ![Gui Swing](https://img.shields.io/badge/GUI-Swing-006B3F?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0zIDNoMThjMS4xIDAgMiAuOSAyIDJ2MTRjMCAxLjEtLjkgMi0yIDJIM2MtMS4xIDAtMi0uOS0yLTJWNWMwLTEuMS45LTIgMi0yem0wIDRoMThWNUgzdjJ6bTAgMnYxMGgxOFY5SDN6Ii8+PC9zdmc+) ![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white) ![Disciplina P2](https://img.shields.io/badge/Disciplina-P2-blue) ![UFRPE UABJ](https://img.shields.io/badge/UFRPE-UABJ-1B2D4F) ![Entrega](https://img.shields.io/badge/Entrega-3_de_4-yellow) ![Licença MIT](https://img.shields.io/badge/licença-MIT-green) 

<br>
<br>

> [!NOTE]
> Projeto desenvolvido pelo **Grupo 1** para compor a **2ª VA** de **Programação 2 (2026.2)**.<br>
> Este Trabalho é vinculado ao Bacharelado em Engenharia da Computação da **Universidade Federal Rural de Pernambuco, Unidade Acadêmica de Belo Jardim (UFRPE/UABJ)**.

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Regras de Negócio](#%EF%B8%8F-regras-de-negócio)
- [Conceitos da Programação Orientada a Objetos](#-conceitos-da-programação-orientada-a-objetos)
- [Instalação e Execução](#-instalação-e-execução)
- [Cronograma de Entregas](#-cronograma-de-entregas)

---

## 📖 Sobre o Projeto

O **UABJoteca** é um sistema de gerenciamento de biblioteca desenvolvido em Java com foco na aplicação prática dos pilares da **Programação Orientada a Objetos (POO)**.

O projeto tem como objetivo controlar a circulação de livros do acervo entre diferentes perfis de leitores (**Alunos** e **Professores**), automatizando prazos de devolução, limites de empréstimos simultâneos e cálculo de multas em caso de atraso, com regras de negócio protegidas por exceções customizadas.

Sua estrutura foi planejada de forma modular e orientada a camadas (`modelos`, `gerenciadores`, `excecoes` e `telas`), integrando regras de domínio bem encapsuladas, persistência de dados em **SQLite (JDBC/DAO)**, interface gráfica em **Java Swing** e exportação de relatórios em **CSV**.

---

## ✨ Funcionalidades

| | Funcionalidade | Descrição |
| :---: | :--- | :--- |
| <sub> </sub> | <sub> </sub> | <sub> </sub> |
| 🖥️ | **Interface Gráfica (Swing)** | Navegação pelo `TelaMenu` para as telas de `TelaLivros`, `TelaUsuarios` e `TelaEmprestimos`, com tabelas, menu de contexto (botão direito) e avisos em caixas de diálogo. |
| 💾 | **Persistência em SQLite** | Criação automática das tabelas (`usuario`, `livro` e `emprestimo`) em `Conexao` e operações no banco via `LivroDAO`, `UsuarioDAO` e `EmprestimoDAO`. |
| 📚 | **Livros (CRUD, Busca e Filtros)** | Cadastro, listagem ordenável, edição, remoção, busca combinada (ID, título, autor ou ISBN) e filtros de disponibilidade (`FiltroLivros`). |
| 👥 | **Usuários (CRUD, Busca e Filtros)** | Cadastro de **Alunos** e **Professores**, edição, remoção, busca, histórico de empréstimos e filtros (`FiltroUsuarios`). |
| 🔄 | **Empréstimos e Devoluções** | Registro com cálculo automático da data prevista, devolução na data atual ou em outra data (`dd/MM/yyyy`), cálculo de multa e exclusão de registros encerrados. |
| ⏰ | **Acompanhamento de Atrasos** | Filtros de empréstimos (`FiltroEmprestimos`) com destaque em vermelho na tabela para os empréstimos atrasados. |
| 📄 | **Relatórios em CSV** | Exportação via `Exportador` para livros, usuários e empréstimos (com opção de período e escolha de separador `;` ou `,`). |
| <sub> </sub> | <sub> </sub> | <sub> </sub> |

---

## ⚖️ Regras de Negócio

| Perfil | Prazo de Devolução | Multa Diária por Atraso | Limite de Empréstimos Simultâneos |
| :--- | :---: | :---: | :---: |
| <sub> </sub> | <sub> </sub> | <sub> </sub> | <sub> </sub> |
| **Aluno** | 7 dias | R$ 1,00 / dia | 3 empréstimos |
| **Professor** | 15 dias | R$ 0,50 / dia | 5 empréstimos |
| <sub> </sub> | <sub> </sub> | <sub> </sub> | <sub> </sub> |

**Validações e exceções do sistema:**
- `LivroIndisponivelException`: impede empréstimo quando não há exemplares disponíveis.
- `LimiteEmprestimosException`: bloqueia novos empréstimos ao atingir o limite do usuário.
- `EmprestimoEncerradoException`: impede devolver novamente um empréstimo já encerrado.
- `OperacaoInvalidaException`: valida campos obrigatórios, impede ISBN ou matrícula duplicados, impede reduzir o estoque abaixo da quantidade emprestada e bloqueia a remoção de livros ou usuários com empréstimos em aberto.
- `RegistroNaoEncontradoException`: indica que o ID informado não existe no banco.
- **Integridade de datas e banco**: `IllegalArgumentException` para data de devolução anterior ao empréstimo e restrições no SQLite (`UNIQUE` em `isbn`/`matricula` e `FOREIGN KEY ... ON DELETE RESTRICT`).

---

## 🧩 Conceitos da Programação Orientada a Objetos

| Conceito | Onde aparece | Aplicação no Projeto |
| :--- | :--- | :--- |
| <sub> </sub> | <sub> </sub> | <sub> </sub> |
| **Classe Abstrata** | `Usuario` | Reúne os atributos comuns (`id`, `nome`, `matricula`, `limite`) e define os métodos abstratos de prazo, taxa, limite máximo e tipo. |
| **Herança** | `Aluno` e `Professor` | Estendem `Usuario` e implementam as regras específicas de cada perfil sem duplicar código. |
| **Polimorfismo** | `Emprestimo` e telas | Chamam `getPrazo()`, `getTaxa()`, `getLimiteMaximo()` e `getTipo()` via `Usuario` sem `if` para tratar o tipo nas regras de negócio. |
| **Encapsulamento** | `Livro`, `Usuario` e `Emprestimo` | Atributos privados controlados por métodos como `emprestarExemplar()`, `devolverExemplar()`, `somarLimite()`, `subtrairLimite()` e `devolver()`. |
| **Sobrecarga** | `modelos`, `gerenciadores` e `UtilidadesTelas` | Construtores para novo registro vs. leitura do banco, `encerrarEmprestimo()`, `buscarLivros()` e `ajustarTamanho()`. |
| **Relacionamentos** | `Emprestimo`, `gerenciadores` e `dao` | Agregação entre `Emprestimo`, `Usuario` e `Livro`, além da separação entre interface (`telas`), regras (`gerenciadores`), domínio (`modelos`) e banco (`dao`). |
| <sub> </sub> | <sub> </sub> | <sub> </sub> |

---

## 🚀 Instalação e Execução

> [!IMPORTANT]
> Este projeto requer o **Java JDK 17** ou superior instalado na máquina.

### Opção 1: Clonando o Repositório

1. Clone o projeto e acesse a pasta.
2. Execute o arquivo **TelaMenu.java** localizado em `src/main/java/telas` na sua IDE de preferência.

### Opção 2: Pelo Executável

1. Baixe o arquivo `biblioteca-ENTREGA-4.jar` [aqui](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/releases/tag/entrega4).
2. Abra o arquivo baixado diretamente normalmente para iniciar o sistema.

### Opção 3: Banco de Dados para Testes (Opcional)

Caso queira testar o sistema imediatamente com registros de exemplo:

1. Na mesma [página da release](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/releases/tag/entrega4), baixe o arquivo `biblioteca.db`, que já contém livros, usuários e empréstimos cadastrados.
2. Coloque o arquivo `biblioteca.db` na mesma pasta onde você salvou o `biblioteca-ENTREGA-4.jar` (ou na pasta raiz do projeto, caso execute pelo código-fonte).
3. Abra o arquivo baixado para iniciar o sistema.

---

## 📆 Cronograma de Entregas

- [x] **Entrega 1 (`06/11`) - Modelagem:** Diagrama UML e protótipos de tela. [<kbd>🏷️ entrega1</kbd>](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/tree/entrega1)
- [X] **Entrega 2 (`26/11`) - Núcleo do Domínio:** Classes de modelo, regras de negócio aplicadas, exceções e main funcional no terminal. [<kbd>🏷️ entrega2</kbd>](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/tree/entrega2)
- [X] **Entrega 3 (`26/11`) - Persistência:** Integração com banco SQLite, criação automática de tabelas e classes DAO. [<kbd>🏷️ entrega3</kbd>](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/tree/entrega3)
- [X] **Entrega 4 (`03/12`) - Versão Final:** Interface gráfica completa em Swing, tratamento visual de erros e exportação CSV. [<kbd>🏷️ entrega4</kbd>](https://github.com/Projeto-POO-Grupo-1-UFRPE-UABJ/biblioteca-java/tree/entrega4)
