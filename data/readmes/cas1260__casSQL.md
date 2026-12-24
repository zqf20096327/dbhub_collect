# casSQL

[![Release](https://img.shields.io/github/v/release/cas1260/casSQL?label=release)](https://github.com/cas1260/casSQL/releases/latest)
[![CI](https://github.com/cas1260/casSQL/actions/workflows/ci.yml/badge.svg)](https://github.com/cas1260/casSQL/actions/workflows/ci.yml)
[![Licença](https://img.shields.io/github/license/cas1260/casSQL)](LICENSE)

**Banco de dados relacional escrito em Rust que fala o protocolo e a linguagem do Microsoft SQL Server.** SSMS, DBeaver, `sqlcmd` e os drivers ODBC, JDBC e .NET conectam nele sem driver próprio: o casSQL implementa o **MS-TDS 7.4 / 8.0**, o **T-SQL**, armazenamento próprio com **WAL** e **MVCC**, backup em **`.bak`**, **RBAC** e **SQL Agent**. Acompanha o **cas Management Studio** (`casstudio`), ferramenta gráfica no estilo do SSMS, e instaladores para Windows, macOS e Linux.

> **Alpha / Beta.** Serve hoje para desenvolvimento, homologação, automação e cargas leves. **Não use como único lugar de dados que você não pode perder:** a recuperação foi testada com quedas do processo, mas não com corte físico de energia, e ainda há limites conhecidos. Leia as [Limitações conhecidas](#limitações-conhecidas) antes de decidir.

---

## Sumário

- [Situação atual](#situação-atual)
- [O que mudou da 0.2.0 para a 0.2.1](#o-que-mudou-da-020-para-a-021)
- [O que mudou da 0.1.1 para a 0.2.0](#o-que-mudou-da-011-para-a-020)
- [Correções da auditoria](#correções-da-auditoria)
- [Início rápido](#início-rápido)
- [O que vem no projeto](#o-que-vem-no-projeto)
- [Downloads](#downloads)
- [Instalação](#instalação)
  - [Docker](#docker)
- [Como usar](#como-usar)
- [Trazer um banco do SQL Server](#trazer-um-banco-do-sql-server)
- [Principais recursos](#principais-recursos)
- [Compatibilidade verificada](#compatibilidade-verificada)
- [Notas de segurança](#notas-de-segurança)
- [Limitações conhecidas](#limitações-conhecidas)
- [Compilar a partir do código-fonte](#compilar-a-partir-do-código-fonte)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como contribuir](#como-contribuir)
- [Publicar uma nova versão](#publicar-uma-nova-versão)
- [Documentação](#documentação)
- [Licença](#licença)

---

## Situação atual

| | |
| :--- | :--- |
| **Versão publicada** | [`v0.2.1`](https://github.com/cas1260/casSQL/releases/tag/v0.2.1), de 2026-12-24. Anterior: [`v0.2.0`](https://github.com/cas1260/casSQL/releases/tag/v0.2.0), de 2026-12-21 |
| **Novo na `0.2.1`** | Versão de correções: gravações simultâneas, deadlock, cancelamento, recuperação após queda, `RESTORE`, busca por texto com índice, `JOIN` entre tipos diferentes e permissões. Traz a imagem [Docker](#docker) `webfinan/cassql`. Veja [o que mudou](#o-que-mudou-da-020-para-a-021). |
| **Testes da `0.2.1`** | 931 testes Rust aprovados, 0 falhas e 13 ignorados; os três de cluster (sharding, reposição de nó e mTLS) rodaram à parte e passaram. Os 13 arquivos de teste da interface passaram. Clippy sem erros no Windows e no Linux. Com os executáveis do pacote Windows: SqlClient, ODBC 17 e 18, JDBC e bibliotecas SMO; 8 sessões gravando a mesma linha sem perder alteração; 12 cenários de queda do processo sem perder linha confirmada. Medido em 2026-12-24. |
| **Não testado na `0.2.1`** | Corte físico de energia, interface gráfica do SSMS e imagem Docker em servidor Linux real ou acessada de outro computador. |
| **Novo na `v0.1.1`** | Serviço nativo do Windows · `datetime2(7)` com precisão de 100 ns · `json` e `vector` binários no TDS · `RESTORE` de `.bak` do Microsoft SQL Server (parcial) · `FOR ATTACH` corrigido. Detalhes no [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `v0.1.1`** | 466 passando, 0 falhas, 4 ignorados (dependem de arquivos reais do SQL Server). Clippy com `--all-targets -D warnings` sem avisos. Medido em 2026-12-04, no Windows x64. |
| **Novo na `0.2.0`** | Servidor anunciado como SQL Server 2025 RTM (`17.0.1000.7`, nível 170): `REGEXP_*`, funções fuzzy, `BASE64_*`, `UNISTR`, `\|\|`, `PRODUCT`, `JSON_*AGG`, conferência de permissões

[...截断...]

 no caminho procedural e [autenticação do Windows](#autenticação-do-windows) (SSPI sobre TLS, logins `FROM WINDOWS`). Veja as [correções da auditoria](#correções-da-auditoria) e o [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `0.2.0`** | 703 testes Rust e 313 JavaScript aprovados, 0 falhas e 13 testes Rust ignorados; três deles são E2E de cluster (sharding, reposição de nó e mTLS), que rodam à parte, em job manual ou noturno. Clippy sem erros em `--workspace --all-targets --locked -- -D warnings` no Windows, Linux e macOS, com Rust 1.100.1. O Cargo emite 14 avisos de manifesto: 4 campos e 10 dependências declarados e não usados. Biblioteca SMO 181.48.0: 43 de 43 cenários, contra o ZIP Windows candidato. Medido em 2026-12-20 e 2026-12-21. |
| **Não homologado na `0.2.0`** | Microsoft Entra em tenant real (só com emissor de teste), interface gráfica do SSMS 21/22, login sem `sysadmin` em cópia de dados real e Kerberos em domínio. Pacotes macOS sem assinatura nem notarização. |
| **Auditoria T-SQL** | 462 comandos: 247 `PASS`, 76 `PARTIAL`, 0 `FAIL`, 131 `UNSUPPORTED`, 8 `DEPRECATED`. Feita em 2026-11-30, na `v0.1.0`, e **não repetida** na `v0.1.1` nem na `0.2.0`. Placar completo na [Matriz de Compatibilidade](docs/MATRIZ_COMPATIBILIDADE.md). |

> **Não volte da `v0.1.1` para a `v0.1.0` com os mesmos dados.** O formato em disco de datas e de `vector` mudou, e a `v0.1.0` não recusa o formato novo: ela abre a pasta de dados sem erro e devolve `NULL` no lugar das linhas, e restaura um `.bak` novo sem avisar. No sentido contrário funciona: a `v0.1.1` lê pastas de dados e `.bak` da `v0.1.0` (os valores que ela gravou continuam com 6 casas decimais). Faça backup antes de atualizar.

---

## O que mudou da 0.2.0 para a 0.2.1

Versão de correções, sem grandes recursos novos. O detalhe de cada item, os avisos e os limites estão no [`CHANGELOG.md`](CHANGELOG.md).

> **Antes de atualizar:** faça uma cópia da pasta de dados com o servidor parado. A atualização não conserta valores que a `0.2.0` já gravou errado: confira saldos, estoques e contadores que várias sessões alteram ao mesmo tempo. A primeira abertura refaz os índices e pode demorar mais.

### Dados e transações

- **Gravações simultâneas:** duas sessões na mesma linha não apagam mais a alteração uma da outra, e valor desfeito não volta para a tabela.
- **Leitura:** consultas não mostram mais dado ainda não confirmado por outra transação.
- **Chaves e FK:** transações simultâneas não geram mais chave duplicada nem linha filha sem pai, e a exclusão em cascata alcança todos os níveis.
- **Deadlock (1205):** encerra a transação da vítima, como no SQL Server.
- **`XACT_ABORT ON`:** vale também em procedure chamada pelo programa.
- **Cancelar a consulta:** para o lote inteiro e desfaz o comando em curso.
- **`SET LOCK_TIMEOUT` e `sp_getapplock`:** respeitam o prazo pedido.
- **`KILL`:** interrompe o comando em execução.
- **`OUTPUT ... INTO`:** respeita a transação e as restrições da tabela de destino.

### Consultas

- **Busca em texto com índice:** acha também as linhas que só diferem em maiúsculas.
- **`JOIN` entre tipos diferentes:** acha os pares; número com texto que não converte passa a dar erro 245.
- **`UPDATE`, `DELETE` e `MERGE`:** alvo ambíguo é recusado.
- **`WHILE` e `GOTO`:** não param mais em 100.000 voltas.

### Estrutura do banco

- **`ALTER TABLE`:** regrava as linhas existentes, sem valor na coluna errada.
- **`sp_rename`:** não apaga mais o objeto que já tinha o nome novo.
- **`ROLLBACK` de `CREATE`, `DROP` e índices:** não desfaz o que outra sessão confirmou.
- **Renomear banco:** usuários, permissões e chaves acompanham.
- **Dono do banco:** `ALTER AUTHORIZATION ON DATABASE` e `sp_changedbowner` funcionam.
- **`READ_ONLY` e `OFFLINE`:** recusam também a gravação vinda de outro banco.

### Backup, queda e parada

- **Recuperação depois de uma queda:** corrigidos casos de linhas perdidas, duplicadas ou ilegíveis e de servidor que não abria.
- **`RESTORE`:** refaz 