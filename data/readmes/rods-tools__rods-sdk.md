# Rods SDK

Organize o trabalho de agentes de código do pedido à revisão. O Rods dá aos agentes as regras e o contexto do projeto e executa mudanças em uma cópia isolada do repositório.

## Como funciona

Neste exemplo, você pede para adicionar uma exportação CSV ao seu projeto.

```mermaid
flowchart TD
    pedido(["1. Você pede uma mudança"]) --> rods["2. O Rods prepara uma cópia isolada"]
    rods --> agente["3. O agente implementa a mudança"]
    agente --> revisao{"4. A mudança passa na revisão?"}
    revisao -->|Aprovada| aplicar["5. O Rods confere e aplica a mudança"]
    revisao -->|Precisa de ajustes| corrigir["O agente corrige dentro do limite"]
    corrigir --> revisao
    revisao -->|Limite atingido| guardar["O Rods guarda o patch para você"]
    classDef destaque fill:#dafbe1,stroke:#1a7f37,color:#116329,stroke-width:2px
    class pedido,aplicar destaque
```

- **Regras do projeto** ficam na pasta `.ai/` e orientam os agentes.
- **Context Engine** encontra trechos relevantes do código. **RTK** compacta saídas de comandos, testes e logs.
- **Testes e revisão** ajudam a verificar a mudança antes de aplicá-la. Se houver um comando de teste configurado, ele roda antes da revisão. Se a branch ou o commit original mudar, o patch fica disponível para aplicação manual.

## Comece em um projeto Git

Com Node.js 20 ou superior, rode na raiz do projeto:

```bash
npm install -g @pedrohrferreira/rods-sdk
rods init .
context project add meu-projeto .
context ingest .
context search "onde ficam as rotas da API?" --limit 5
```

Para executar o fluxo do diagrama, configure as CLIs autenticadas e os modelos em `.ai/config.json` e defina `escalation.mode` como `"execute"`. Exemplo com Codex para implementar e Claude para revisar:

```bash
rods flow run "Adicione uma exportação CSV de faturas" --root . --mode codex+claude
```

As CLIs de Codex, Claude e Gemini podem consumir créditos ou assinatura do provedor. A [execução estritamente local](docs/local-first-mvp-status.md) permanece bloqueada até que o Rods consiga verificar a rota até o modelo local.

## Mais documentação

- [Guia de referência](docs/guia-do-rods-sdk.md#uso-disponível-hoje) com comandos, configuração, Desktop e relatórios
- [Integração com Codex](docs/codex.md)
- [Licença MIT](LICENSE) · [Privacidade](PRIVACY.md) · [Termos](TERMS.md)
