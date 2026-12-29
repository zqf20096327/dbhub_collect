# casSQL

[![Release](https://img.shields.io/github/v/release/cas1260/casSQL?label=release)](https://github.com/cas1260/casSQL/releases/latest)
[![CI](https://github.com/cas1260/casSQL/actions/workflows/ci.yml/badge.svg)](https://github.com/cas1260/casSQL/actions/workflows/ci.yml)
[![Licença](https://img.shields.io/github/license/cas1260/casSQL)](LICENSE)

**Português** | [English](README.en.md)

**Banco de dados relacional escrito em Rust que fala o protocolo e a linguagem do Microsoft SQL Server.** SSMS, DBeaver, `sqlcmd` e os drivers ODBC, JDBC e .NET conectam nele sem driver próprio: o casSQL implementa o **MS-TDS 7.4 / 8.0**, o **T-SQL**, armazenamento próprio com **WAL** e **MVCC**, backup em **`.bak`**, **RBAC** e **SQL Agent**. Acompanha o **cas Management Studio** (`casstudio`), ferramenta gráfica no estilo do SSMS, e instaladores para Windows, macOS e Linux.

> **Alpha / Beta.** Serve hoje para desenvolvimento, homologação, automação e cargas leves. **Não use como único lugar de dados que você não pode perder:** a recuperação foi testada com quedas do processo, mas não com corte físico de energia, e ainda há limites conhecidos. Leia as [Limitações conhecidas](#limitações-conhecidas) antes de decidir.

---

## Sumário

- [Situação atual](#situação-atual)
- [O que mudou da 0.2.2 para a 0.2.3](#o-que-mudou-da-022-para-a-023)
- [O que mudou da 0.2.1 para a 0.2.2](#o-que-mudou-da-021-para-a-022)
- [O que mudou da 0.2.0 para a 0.2.1](#o-que-mudou-da-020-para-a-021)
- [O que mudou da 0.1.1 para a 0.2.0](#o-que-mudou-da-011-para-a-020)
- [Correções da auditoria](#correções-da-auditoria)
- [Início rápido](#início-rápido)
- [O que vem no projeto](#o-que-vem-no-projeto)
- [Downloads](#downloads)
- [Instalação](#instalação-1)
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
| **Versão publicada** | [`v0.2.4`](https://github.com/cas1260/casSQL/releases/tag/v0.2.4), de 2026-12-28. Anterior: [`v0.2.3`](https://github.com/cas1260/casSQL/releases/tag/v0.2.3), de 2026-12-27 |
| **Novo na `0.2.4`** | Service Broker, CLR (C#) e Ledger (blockchain), e correções em tabelas temporárias, colunas calculadas, conversões e permissões. Veja o que mudou, o que conferir antes de atualizar e os limites no [`CHANGELOG.md`](CHANGELOG.md#024---2026-12-28). |
| **Novo na `0.2.3`** | Versão de correções: `MERGE` e restrições, travas e índices únicos, TDS e reset do pool, DDL interrompido, permissões e pacote RPM. Veja [o que mudou e os limites](#o-que-mudou-da-022-para-a-023). |
| **Testes da `0.2.3`** | Windows: 1.091 testes Rust aprovados, 0 falhas e 16 ignorados. Ubuntu 24.04: 1.041 aprovados, 0 falhas e 14 ignorados. macOS 27.3.1 (M1 Pro): 1.041 aprovados, 0 falhas e 14 ignorados, em 2026-12-27. 313 da interface; os três testes de cluster que exigem OpenSSL passaram à parte; Clippy sem erros nos dois; 400 cenários de queda sorteados no Ubuntu; SqlClient 8.0.0, ODBC 17 e 18, JDBC 13.6.3 e SMO 181.48.0 no Windows; pastas e backups da `0.2.0`, `0.2.1` e `0.2.2` conferidos com `DBCC CHECKDB`. Medido em 2026-12-27. |
| **Não testado na `0.2.3`** | Instaladores gráficos e serviço do macOS, macOS num Mac Intel, interface gráfica do SSMS, corte físico de energia, execução do instalador `.exe` de ponta a ponta, o serviço em um Linux com systemd e a imagem Docker em servidor Linux real ou acessada de outro computador. |
| **Novo na `0.2.2`** | Versão de correções: falha ao gravar

[...截断...]

 o log, arquivo preso por outro programa, `ROLLBACK`, `sp_getapplock`, reset do pool, `RESTORE`, cluster e permissões. Acrescenta a opção `--listen-local-ips` para `localhost` no Windows. Veja [o que mudou e os limites](#o-que-mudou-da-021-para-a-022). |
| **Testes da `0.2.2`** | 996 testes Rust aprovados, 0 falhas e 14 ignorados; 313 da interface; os três testes de cluster que exigem OpenSSL passaram à parte; Clippy sem erros no Windows. Medido em 2026-12-25. Imagem Docker testada em 2026-12-25, com Docker Desktop no Windows: 24 verificações, 0 falhas (subir do zero, manter dados ao recriar, queda com transação aberta, backup e `RESTORE`, `CHECKDB`, TLS e pasta da `0.2.0`). |
| **Drivers externos na `0.2.2`** | SqlClient, ODBC 17 e 18, JDBC e as bibliotecas SMO do SSMS foram testados no Windows. |
| **Não testado na `0.2.2`** | Linux, macOS, imagem Docker em servidor Linux real ou acessada de outro computador, a interface gráfica do SSMS e o corte físico de energia. |
| **Novo na `0.2.1`** | Versão de correções: gravações simultâneas, deadlock, cancelamento, recuperação após queda, `RESTORE`, busca por texto com índice, `JOIN` entre tipos diferentes e permissões. Traz a imagem [Docker](#docker) `webfinan/cassql`. Veja [o que mudou](#o-que-mudou-da-020-para-a-021). |
| **Testes da `0.2.1`** | 931 testes Rust aprovados, 0 falhas e 13 ignorados; os três de cluster (sharding, reposição de nó e mTLS) rodaram à parte e passaram. Os 13 arquivos de teste da interface passaram. Clippy sem erros no Windows e no Linux. Com os executáveis do pacote Windows: SqlClient, ODBC 17 e 18, JDBC e bibliotecas SMO; 8 sessões gravando a mesma linha sem perder alteração; 12 cenários de queda do processo sem perder linha confirmada. Medido em 2026-12-24. |
| **Não testado na `0.2.1`** | Corte físico de energia, interface gráfica do SSMS e imagem Docker em servidor Linux real ou acessada de outro computador. |
| **Novo na `v0.1.1`** | Serviço nativo do Windows · `datetime2(7)` com precisão de 100 ns · `json` e `vector` binários no TDS · `RESTORE` de `.bak` do Microsoft SQL Server (parcial) · `FOR ATTACH` corrigido. Detalhes no [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `v0.1.1`** | 466 passando, 0 falhas, 4 ignorados (dependem de arquivos reais do SQL Server). Clippy com `--all-targets -D warnings` sem avisos. Medido em 2026-12-04, no Windows x64. |
| **Novo na `0.2.0`** | Servidor anunciado como SQL Server 2025 RTM (`17.0.1000.7`, nível 170): `REGEXP_*`, funções fuzzy, `BASE64_*`, `UNISTR`, `\|\|`, `PRODUCT`, `JSON_*AGG`, conferência de permissões no caminho procedural e [autenticação do Windows](#autenticação-do-windows) (SSPI sobre TLS, logins `FROM WINDOWS`). Veja as [correções da auditoria](#correções-da-auditoria) e o [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `0.2.0`** | 703 testes Rust e 313 JavaScript aprovados, 0 falhas e 13 testes Rust ignorados; três deles são E2E de cluster (sharding, reposição de nó e mTLS), que rodam à parte, em job manual ou noturno. Clippy sem erros em `--workspace --all-targets --locked -- -D warnings` no Windows, Linux e macOS, com Rust 1.100.1. O Cargo emite 14 avisos de manifesto: 4 campos e 10 dependências declarados e não usados. Biblioteca SMO 181.48.0: 43 de 43 cenários, contra o ZIP Windows candidato. Medido em 2026-12-20 e 2026-12-21. |
| **Não homologado na `0.2.0`** | Microsoft Entra em tenant real (só com emissor de teste), interface gráfica do SSMS 21/22, login sem `sysadmin` em cópia de dados real e Kerberos em domínio. Pacotes macOS sem assinatura nem notarização. |
| **Auditoria T-SQL** | 462 comandos: 247 `PASS`, 76 `PARTIAL`, 0 `FAIL`, 131 `UNSUPPORTED`, 8 `DEPRECATED`. Feita em 2026-11-30, na `v0.1.0`, e **não repetida** na `v0.1.1` nem na `0.2.0`. Placar completo na [Matriz de Compatibilidade](docs/MATRIZ_COMPATIBILIDADE.md). |

> **Não volte da `v0.1.1` para a `v0.1.0` com os mesmos dados.** O formato em disco de datas e de `vector` mudou, e a `v0.1.0` não recusa o formato novo: ela abr