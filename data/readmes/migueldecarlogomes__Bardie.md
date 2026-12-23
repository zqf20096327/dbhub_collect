<div align="center">

<img src=".github/logo.png" width="120" alt="Logo do Bardie" />

# Bardie

**Jogo competitivo de rolê em bares de Curitiba**

Check-in num bar de verdade, partida da noite com quem está lá e pontos pelo que acontece no rolê.

[![Abrir o app](https://img.shields.io/badge/abrir_o_app-bardie--mu.vercel.app-D10000?style=for-the-badge)](https://bardie-mu.vercel.app)
![Status](https://img.shields.io/badge/status-em_teste_com_amigos-0A0A0A?style=for-the-badge)

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![React Native](https://img.shields.io/badge/React_Native-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Expo](https://img.shields.io/badge/Expo_SDK_58-000020?style=flat-square&logo=expo&logoColor=white)
![Node](https://img.shields.io/badge/Node_+_Hono-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres_+_PostGIS-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white)

</div>

> [!NOTE]
> **Este é o repositório demonstrativo do Bardie.** Ele mostra a estrutura real do projeto: as mesmas pastas e os nomes reais dos arquivos, com um README em cada pasta explicando o que ela faz. O código-fonte fica num repositório privado. Posso mostrar e explicar o código numa conversa ou entrevista: é só me chamar pelo [meu perfil](https://github.com/migueldecarlogomes).

---

## 🎯 A ideia

Sair pro bar já é um jogo: sinuca, dardo, truco, karaokê, conhecer gente nova. O Bardie transforma a noite numa **partida**. Cada bar tem a sua, todo mundo que fez check-in ali joga junto, e no fim sai o **MVP da noite**. Os pontos alimentam rankings do bar ("Dono do Pedrão"), da cidade e do seu grupo de amigos.

O foco é o **rolê, não o álcool**: beber nunca vale mais ponto que o resto, e as travas de saúde não podem ser desligadas por ninguém.

## ✨ O que dá pra fazer

| | |
|---|---|
| 📍 **Partida da noite** | Check-in confirmado pelo GPS, placar ao vivo, feed do que está rolando e votação do MVP. |
| 🔒 **Salas privadas** | Aniversário ou rolê em casa, com regras ajustáveis e convite por código, link ou QR. |
| 🗳️ **Rolê marcado** | Escolhe até 5 bares, a turma vota e a votação fecha sozinha antes do rolê. |
| 🛡️ **Bandos** | Grupos fixos de amigos com placar próprio, elo pessoal e títulos do mês. |
| 📸 **Social** | Feed, stories, álbum do rolê, chat, amizades, bloquear e denunciar. |
| 💚 **Cuidado** | Limites de bebida que não se desligam, pedido de ajuda pra galera e contato de confiança. |

## 🗂️ Estrutura do projeto

Toque numa pasta pra ver os arquivos dela e o que ela faz.

```
Bardie/
├── Bardie.UI/              📱 o app (Expo + React Native)
│   ├── src/
│   │   ├── app/            providers, portão de entrada e navegação
│   │   ├── features/       o jogo, uma pasta por assunto (12)
│   │   └── shared/         kit visual, hooks, serviços e tema
│   ├── assets/             ícones, logo e animação de abertura
│   ├── public/             PWA: página base, manifesto e service worker
│   └── tests/              testes do app
├── Bardie.API/             ⚙️ o back
│   ├── src/modules/        API em Node: rotas + validação + banco (22 módulos)
│   ├── supabase/
│   │   ├── migrations/     o banco versionado (65 migrações)
│   │   ├── functions/      Edge Functions (login, fotos, mapa, push)
│   │   └── tests/          550+ checagens das regras do jogo
│   └── tests/              testes da API
├── api/                    entrada da API na Vercel
├── docs/                   spec do jogo, arquitetura e configuração
└── .github/workflows/      testes, cópia do banco e manutenção automáticos
```

| Pasta | O que tem |
|---|---|
| [`Bardie.UI/`](Bardie.UI) | O app, com o mapa de todas as features |
| [`Bardie.UI/src/features/partida/`](Bardie.UI/src/features/partida) | O coração do jogo: a partida da noite |
| [`Bardie.UI/src/features/planos/`](Bardie.UI/src/features/planos) | Criar rolê e a votação de bar |
| [`Bardie.API/`](Bardie.API) | O back: API, banco e testes |
| [`Bardie.API/supabase/migrations/`](Bardie.API/supabase/migrations) | Todas as migrações do banco |
| [`docs/`](docs) | Os documentos do projeto |

## 🏗️ Arquitetura

```mermaid
flowchart LR
    App["📱 App / PWA<br/>Expo + React Native"] -->|HTTPS| API["⚙️ API<br/>Node + Hono + Zod<br/>(Vercel)"]
    App -->|login e tempo real| SB
    API -->|funções SQL| SB[("🐘 Supabase<br/>Postgres + PostGIS<br/>RLS + pg_cron")]
    SB --> Edge["⚡ Edge Functions<br/>push, fotos, mapa"]
    App --> OSM["🗺️ OpenStreetMap"]
    App --> Cloud["🖼️ Cloudinary"]
```

- **O app** é um código só pra Android, iOS e web. Na prática, a turma usa como PWA no iPhone, então câmera, GPS e notificações precisam funcionar no navegador.
- **A API** junta as respostas, valida tudo que chega e controla o limite de pedidos.
- **O banco** guarda as regras do jogo. Pontos, check-in e travas rodam em funções SQL, numa transação só.
- **As camadas do app** só dependem num sentido (`app → features → shared`), e o lint barra import no sentido errado.

## 🧠 Decisões técnicas

**Regras do jogo no banco, não no app.** Se o celular decidisse o ponto, bastaria alterar o app pra trapacear. E se a regra estivesse espalhada em várias chamadas, duas ações ao mesmo tempo poderiam furar um limite. No SQL, tudo acontece de uma vez ou nada acontece.

**Um relógio no servidor.** Uma tarefa agendada roda a cada minuto: abre e fecha as partidas pelo horário de cada bar, fecha as votações e entrega os títulos do mês. Nada depende de alguém estar com o app aberto.

**Segurança em camadas.**
- Row Level Security em todas as tabelas.
- Limite de tentativas no login, sem revelar quais apelidos existem.
- Modo fantasma pra quem não quer aparecer pra desconhecidos.
- Uma "porta" que deixa só a API falar com o banco em nome das pessoas.

**Custo zero.** Tudo cabe no plano grátis de cada serviço. Por isso o mapa usa OpenStreetMap em vez de Google Maps.

**Testado de verdade.**
- Mais de **550 checagens** das regras do jogo rodam contra o banco, com PGlite.
- A API e o app também têm testes.
- Tipos, lint e formatação passam antes de todo commit.

## 📊 Em números

| | |
|---|---|
| Arquivos no projeto | 470+ |
| Migrações de banco | 65 |
| Checagens das regras no banco | 550+ |
| Áreas do app | 12 |
| Módulos da API | 22 |
| Custo mensal | R$ 0 |

## 🛠️ Como trabalho

- **Duas branches:** `develop` (testes, com banco próprio) e `main` (produção). Cada uma tem o seu site.
- **Banco versionado:** toda mudança é uma migração nova, aplicada primeiro no banco de testes.
- **Revisão antes de subir:** testes, revisão de código e conferência do deploy em todo envio.
- **Com IA no dia a dia:** uso o Claude Code como par de programação, com regras do projeto escritas pra ele seguir.

---

<div align="center">

Feito em Curitiba por **[Miguel de Carlo Gomes](https://github.com/migueldecarlogomes)**

<sub>© 2026 Miguel de Carlo Gomes. Todos os direitos reservados.</sub>

</div>
