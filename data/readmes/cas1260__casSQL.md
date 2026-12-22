# casSQL

[![Release](https://img.shields.io/github/v/release/cas1260/casSQL?label=release)](https://github.com/cas1260/casSQL/releases/latest)
[![CI](https://github.com/cas1260/casSQL/actions/workflows/ci.yml/badge.svg)](https://github.com/cas1260/casSQL/actions/workflows/ci.yml)
[![Licença](https://img.shields.io/github/license/cas1260/casSQL)](LICENSE)

**Banco de dados relacional escrito em Rust que fala o protocolo e a linguagem do Microsoft SQL Server.** SSMS, DBeaver, `sqlcmd` e os drivers ODBC, JDBC e .NET conectam nele sem driver próprio: o casSQL implementa o **MS-TDS 7.4 / 8.0**, o **T-SQL**, armazenamento próprio com **WAL** e **MVCC**, backup em **`.bak`**, **RBAC** e **SQL Agent**. Acompanha o **cas Management Studio** (`casstudio`), ferramenta gráfica no estilo do SSMS, e instaladores para Windows, macOS e Linux.

> **Alpha / Beta.** Serve hoje para desenvolvimento, homologação, automação e cargas leves. **Não use como único lugar de dados que você não pode perder:** há um defeito conhecido de perda de linhas após queda do processo. Leia as [Limitações conhecidas](#limitações-conhecidas) antes de decidir.

---

## Sumário

- [Situação atual](#situação-atual)
- [O que mudou da 0.1.1 para a 0.2.0](#o-que-mudou-da-011-para-a-020)
- [Correções da auditoria](#correções-da-auditoria)
- [Início rápido](#início-rápido)
- [O que vem no projeto](#o-que-vem-no-projeto)
- [Downloads](#downloads)
- [Instalação](#instalação)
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
| **Versão publicada** | [`v0.2.0`](https://github.com/cas1260/casSQL/releases/tag/v0.2.0), de 2026-12-21. Anterior: [`v0.1.1`](https://github.com/cas1260/casSQL/releases/tag/v0.1.1), de 2026-12-04 |
| **Novo na `v0.1.1`** | Serviço nativo do Windows · `datetime2(7)` com precisão de 100 ns · `json` e `vector` binários no TDS · `RESTORE` de `.bak` do Microsoft SQL Server (parcial) · `FOR ATTACH` corrigido. Detalhes no [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `v0.1.1`** | 466 passando, 0 falhas, 4 ignorados (dependem de arquivos reais do SQL Server). Clippy com `--all-targets -D warnings` sem avisos. Medido em 2026-12-04, no Windows x64. |
| **Novo na `0.2.0`** | Servidor anunciado como SQL Server 2025 RTM (`17.0.1000.7`, nível 170): `REGEXP_*`, funções fuzzy, `BASE64_*`, `UNISTR`, `\|\|`, `PRODUCT`, `JSON_*AGG`, conferência de permissões no caminho procedural e [autenticação do Windows](#autenticação-do-windows) (SSPI sobre TLS, logins `FROM WINDOWS`). Veja as [correções da auditoria](#correções-da-auditoria) e o [`CHANGELOG.md`](CHANGELOG.md). |
| **Testes da `0.2.0`** | 703 testes Rust e 313 JavaScript aprovados, 0 falhas e 13 testes Rust ignorados; três deles são E2E de cluster (sharding, reposição de nó e mTLS), que rodam à parte, em job manual ou noturno. Clippy sem erros em `--workspace --all-targets --locked -- -D warnings` no Windows, Linux e macOS, com Rust 1.100.1. O Cargo emite 14 avisos de manifesto: 4 campos e 10 dependências declarados e não usados. Biblioteca SMO 181.48.0: 43 de 43 cenários, contra o ZIP Windows candidato. Medido em 2026-12-20 e 2026-12-21. |
| **Não homologado na `0.2.0`** | Microsoft Entra em tenant real (só com emissor de teste), interface gráfica do SSMS 21/22, login sem `sysadmin` em cópia de dados real e Kerberos em domínio. Pacotes macOS sem assinatura nem notarização. |
| **Auditoria T-SQL** | 462 comandos: 247 `PASS`, 76 `PARTIAL`, 0 `FAIL`, 131 `UNSUPPO

[...截断...]

RTED`, 8 `DEPRECATED`. Feita em 2026-11-30, na `v0.1.0`, e **não repetida** na `v0.1.1` nem na `0.2.0`. Placar completo na [Matriz de Compatibilidade](docs/MATRIZ_COMPATIBILIDADE.md). |

> **Não volte da `v0.1.1` para a `v0.1.0` com os mesmos dados.** O formato em disco de datas e de `vector` mudou, e a `v0.1.0` não recusa o formato novo: ela abre a pasta de dados sem erro e devolve `NULL` no lugar das linhas, e restaura um `.bak` novo sem avisar. No sentido contrário funciona: a `v0.1.1` lê pastas de dados e `.bak` da `v0.1.0` (os valores que ela gravou continuam com 6 casas decimais). Faça backup antes de atualizar.

---

## O que mudou da 0.1.1 para a 0.2.0

Resumo das mudanças da `0.2.0` em relação à `v0.1.1`. Para casos específicos e diferenças em relação ao SQL Server, consulte também o [changelog](CHANGELOG.md) e as [limitações conhecidas](#limitações-conhecidas).

### Compatibilidade com SQL Server 2025

- **Identificação do servidor:** `@@VERSION`, `SERVERPROPERTY`, PreLogin e LOGINACK anunciam SQL Server 2025 RTM (`17.0.1000.7`), em lugar de SQL Server 2022. O protocolo continua MS-TDS 7.4 e 8.0.
- **Nível de compatibilidade 170:** padrão em bancos novos. `ALTER DATABASE ... SET COMPATIBILITY_LEVEL` aceita os níveis de 100 a 170 em passos de 10; níveis inválidos retornam 15048.
- **Migração do catálogo:** ao abrir dados anteriores, `tempdb`, `model` e `msdb` passam para 170. `master` e bancos de usuário preservam o nível registrado; quando esse campo não existe, o padrão legado é 160.
- **Versão interna 998:** anunciada pelo catálogo e gravada nos backups nativos novos, junto com a versão principal 17. O código da `0.2.0` continua restaurando backups nativos da `0.1.1` (versão interna 957).
- **Validação de SMO:** a biblioteca dos SSMS 21 e 22 passou em 43 de 43 cenários; as bibliotecas dos SSMS 19.2 e 20.2 passaram em 15 de 15 por combinação, com limites na geração de scripts e na alteração do nível de compatibilidade. A validação se refere às bibliotecas; veja [Compatibilidade verificada](#compatibilidade-verificada).
- **Metadados de vetores e bloqueio otimizado:** `sys.columns` e `sys.all_columns` informam dimensão e tipo-base de `vector` (`float32`). `sys.databases` expõe `is_optimized_locking_on`, sempre `0`: a otimização em si não foi implementada.
- **Tipos adicionais no catálogo:** `TYPE_ID` e `TYPE_NAME` reconhecem `image`, `text`, `ntext`, `json`, `sql_variant`, `vector` e `sysname`.
- **Identificação da autenticação externa:** `SERVERPROPERTY('IsExternalAuthenticationOnly')` retorna `0`, pois o servidor aceita autenticação SQL.

### Backup, restauração e integridade

- **Múltiplos arquivos e filegroups:** a importação por `.bak` e `FOR ATTACH` abrange tabelas distribuídas por `.ndf`, partições em filegroups diferentes, LOB em filegroup próprio e filegroups somente leitura.
- **Backup parcial `READ_WRITE_FILEGROUPS`:** o `RESTORE DATABASE` importa os grupos presentes. Tabelas de grupos ausentes são ignoradas com aviso.
- **Localização de `.ndf` no `FOR ATTACH`:** ao informar só o `.mdf`, o servidor tenta abrir os `.ndf` pelos caminhos registrados. Se um deles faltar, o erro 5120 identifica o arquivo.
- **Filegroup memory-optimized:** o leitor aceita o contêiner e importa as tabelas em disco. As tabelas memory-optimized são ignoradas com aviso.
- **Metadados de `RESTORE FILELISTONLY`:** `IsReadOnly`, `IsPresent` e `BackupSizeInBytes` vêm do `.bak` Microsoft. O contêiner memory-optimized é identificado como tipo `S`; arquivos removidos deixam de ser listados.
- **Lista de arquivos de `DBCC CHECKPRIMARYFILE`:** arquivos removidos do banco deixam de aparecer mesmo quando ainda constam no `.mdf`.
- **Restauração nativa:** o `RESTORE` valida os dados em uma pasta temporária antes da troca. Se a troca for interrompida, o marcador `restore.pending.json` orienta a recuperação da versão anterior antes da abertura do catálogo.
- **`COMMIT` durável:** os bloqueios da transação são mantidos até a confirmação da gravaçã