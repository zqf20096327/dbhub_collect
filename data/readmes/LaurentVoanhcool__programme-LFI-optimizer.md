
# 🌍 Pipeline Agnes AI — Amélioration de Programme Politique

> **Un seul fichier `index.php`.** Un pipeline multi-agents IA qui analyse, améliore et vérifie un programme politique bloc par bloc, en parallèle, avec rotation de clés API Agnes AI.

![PHP](https://img.shields.io/badge/PHP-8.0%2B-777BB4?logo=php)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite)
![cURL](https://img.shields.io/badge/cURL-multi-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-ready-brightgreen)

---

## 🎯 Objectif

Ce projet prend un programme politique (texte long, style *L'Avenir en commun* ou tout autre document programmatique) et le **réécrit automatiquement** pour le rendre :

- **Plus humaniste** (chaleureux, inclusif, digne, fraternel)
- **Plus moderne** (institutions agiles, numérique responsable, sobriété)
- **Plus écologique** (harmonie avec le vivant, écosystèmes, générations futures)
- **Plus puissant** (clair, mobilisateur, concret, porteur d'espoir)

Chaque bloc est traité par **4 agents IA en parallèle**, puis **fusionné**, **noté** et **retravaillé** si nécessaire — tout cela sans jamais bloquer le navigateur, grâce à un budget de temps et de tokens strict.

---

## 🧠 Architecture des agents

```
                       ┌─────────────────────┐
                       │   PLANIFICATEUR     │  (une seule fois au démarrage)
                       │  analyse l'œuvre    │
                       └──────────┬──────────┘
                                  │
                       ┌──────────▼──────────┐
                       │    SUPERVISEUR      │  (toutes les 5 unités finies)
                       │  contrôle qualité   │
                       └──────────┬──────────┘
                                  │
        ┌─────────────────────────▼─────────────────────────┐
        │              DISPATCHEUR (curl_multi)             │
        │  envoie le bloc aux 4 ouvriers en parallèle       │
        └──┬───────────┬───────────────┬───────────────┬────┘
           │           │               │               │
        ┌──▼──┐     ┌──▼──┐         ┌──▼──┐         ┌──▼──┐
        │👤  │     │🏛️ │         │🌱  │         │⚡  │
        │hum.│     │mod.│         │éco.│         │pui.│
        └──┬──┘     └──┬──┘         └──┬──┘         └──┬──┘
           └───────────┴───────────────┴───────────────┘
                                  │
                       ┌──────────▼──────────┐
                       │    SYNTHÉTISEUR     │
                       │  fusionne en 1 texte│
                       └──────────┬──────────┘
                                  │
                       ┌──────────▼──────────┐
                       │    VÉRIFICATEUR     │
                       │  note /10 + critique│
                       └──────────┬──────────┘
                                  │
                       ┌──────────▼──────────┐
                       │   ACCÉLÉRATEUR      │
                       │ retry si score < 7  │
                       └─────────────────────┘
```

| Agent | Rôle | Déclenchement |
|-------|------|---------------|
| **Planificateur** | Analyse l'œuvre entière, propose une stratégie | Au `init`, une seule fois |
| **Superviseur** | Contrôle qualité périodique | Toutes les 5 unités finies |
| **Dispatcheur** | Envoie le bloc aux 4 ouvriers en parallèle | À chaque `step` |
| **4 Ouvriers** | Humaniste / Moderne / Écologique / Puissant | 4 requêtes `curl_multi` simultanées |
| **Synthétiseur** | Fusionne les 4 propositions en UNE version supérieure | Après les ouvriers |
| **Vérificateur** | Score /10 + critique structurée | Après la synthèse |
| **Accélérateur** | Seconde passe si score < 7, garde-fous temps/tokens | Conditionnel |

---

## ✨ Fonctionnalités clés

- 🔑 **10 clés API en rotation** — collez jusqu'à 10 clés Agnes, chaque ouvrier utilise une clé différente.
- ⚡ **Parallélisme réel** — 4 appels simultanés via `curl_multi`, gain de vitesse ×N.
- 🔁 **Fallback intelligent** — si une clé échoue, retry immédiat avec la suivante (jusqu'à `MAX_QUEUE_ATTEMPTS`).
- ⏱️ **Budget de temps strict** — `BATCH_MAX_DURATION = 55s`, timeouts curl adaptatifs pour ne jamais bloquer.
- 💾 **SQLite intégrée** — base embarquée, aucun serveur MySQL requis.
- 📊 **Journal des agents en direct** — suivez chaque appel (planificateur, superviseur, ouvriers, vérificateur…).
- 🔍 **Comparaison visuelle** — cliquez sur un bloc pour voir *original / amélioré / vérification*.
- 🔒 **Clés côté session** — jamais renvoyées en clair au navigateur (seul `key_id` masqué + stats OK/fail).
- 🧪 **Bouton « Tester les clés »** — ping rapide en parallèle avant de lancer le pipeline.
- 🔄 **Mode auto** — enchaîne les lots tant qu'il reste des blocs à traiter.
- 🛡️ **Anti-blocage** — les blocs coincés en `running` > 5 min sont automatiquement remis en `pending`.
- 🎨 **UI sombre, sans dépendance JS externe** — zéro CDN, zéro framework.

---

## 🚀 Installation

### Prérequis

- **PHP 8.0+** avec extensions `pdo_sqlite` et `curl`
- Un compte [Agnes AI](https://apihub.agnes-ai.com) (ou toute API compatible OpenAI)
- Un serveur web (Apache, Nginx, ou `php -S` pour tester)

### Étapes

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-user>/programme-pipeline.git
cd programme-pipeline

# 2. Placer votre texte source
cp /chemin/vers/programme.txt ./programme.txt

# 3. (Optionnel) Tester en local
php -S localhost:8000

# 4. Ouvrir dans le navigateur
# http://localhost:8000
```

Aucun `composer install`, aucun `npm install` — **un seul fichier**.

---

## 🔧 Configuration

Tout est configurable en tête de `index.php` :

```php
const API_BASE          = 'https://apihub.agnes-ai.com/v1';
const MODEL_TXT         = 'agnes-3.0-flash';
const MAX_KEYS          = 10;
const MAX_QUEUE_ATTEMPTS= 10;
const QUEUE_STALE_SECONDS = 300;
const BATCH_MAX_DURATION  = 55.0;
const BATCH_CURL_TIMEOUT  = 90;
const BLOCK_SIZE          = 1500;      // caractères par bloc
const DEFAULT_AI_MAX_TOK  = 900;       // tokens max par réponse
```

| Constante | Rôle |
|-----------|------|
| `MAX_KEYS` | Nombre max de clés Agnes acceptées (10) |
| `MAX_QUEUE_ATTEMPTS` | Tentatives de retry par appel en cas d'échec |
| `QUEUE_STALE_SECONDS` | Délai avant de considérer un bloc bloqué comme abandonné |
| `BATCH_MAX_DURATION` | Budget temps max par requête AJAX (secondes) |
| `BATCH_CURL_TIMEOUT` | Timeout par appel HTTP simple |
| `RETRY_CURL_TIMEOUT` | Timeout par tentative de retry |
| `BLOCK_SIZE` | Taille cible d'un bloc (en caractères) |

---

## 🎮 Utilisation

1. **Ouvrez la page** dans votre navigateur.
2. **Collez vos clés Agnes** (une par ligne) dans le textarea — jusqu'à 10.
3. Cliquez sur **💾 Enregistrer les clés**.
4. (Recommandé) Cliquez sur **🧪 Tester les clés** pour vérifier qu'elles répondent.
5. Cliquez sur **▶ Démarrer / Initialiser** → le planificateur analyse le texte, les blocs sont créés.
6. Cliquez sur **⏭ Traiter un lot** (manuel) ou **⚡ Mode auto** (enchaîné).
7. Cliquez sur une ligne du tableau pour voir **original / amélioré / vérification** d'un bloc.

---

## 📁 Structure du projet

```
.
├── index.php          # Tout-en-un : backend + frontend + pipeline agents
├── programme.txt      # Votre texte source (à fournir)
├── programme.db       # Base SQLite (créée automatiquement)
└── README.md
```

**Schéma SQLite** (créé automatiquement au premier lancement) :

```sql
CREATE TABLE blocks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    idx INTEGER UNIQUE,
    original TEXT NOT NULL,
    improved TEXT,
    analysis TEXT,
    status TEXT DEFAULT 'pending',   -- pending | running | done | error
    created_at TEXT,
    updated_at TEXT
);

CREATE TABLE logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    block_id INTEGER,
    agent TEXT,
    message TEXT,
    created_at TEXT
);
```

---

## 🔌 Endpoints AJAX

Le fichier expose une API JSON minimaliste via `?action=...` :

| Action | Méthode | Description |
|--------|---------|-------------|
| `set_keys` | POST | Enregistre les clés Agnes (body JSON `{"keys": [...]}`) |
| `get_keys` | GET | Retourne les `key_id` masqués + stats OK/fail |
| `test_keys` | GET | Ping rapide de chaque clé en parallèle |
| `init` | GET | Découpe `programme.txt` en blocs, lance le planificateur |
| `reset` | GET | Vide la base |
| `status` | GET | Progression + liste des blocs + stats clés |
| `step` | GET | Traite un lot (jusqu'à épuisement du budget temps) |
| `logs` | GET | 200 derniers événements agents |
| `block` | GET | Détail d'un bloc (`?id=N`) |

---

## 🧪 Exemple de flux

```
[planificateur] Plan : renforcer la dimension humaniste, ajouter mesures concrètes…
[dispatcheur]  Bloc #3 → 4 ouvriers parallèles
[verificateur] OK — Amélioration nette de la clarté et de la portée humaine
[accelerateur] Score 5/10 → seconde passe
[superviseur]  Les 3 dernières améliorations gagnent en chaleur et en concret. Renforcer les chiffres.
```

---

## 🛡️ Sécurité & bonnes pratiques

- **Ne committez jamais vos clés** — elles sont stockées en `$_SESSION`, jamais écrites sur disque.
- **Protégez l'accès** — ajoutez `.htaccess` / auth basique en production.
- **HTTPS obligatoire** — les clés transitent en POST vers votre serveur (cookies de session en `SameSite=Lax`, `HttpOnly`).
- **Sauvegardez `programme.db`** — c'est votre historique d'améliorations.
- **Rate-limits Agnes** — avec 10 clés, vous pouvez paralléliser sans saturer un seul compte.

---

## 📈 Performances

| Configuration | Vitesse approximative |
|---------------|----------------------|
| 1 clé, pipeline séquentiel | ~1 bloc / 90 s |
| 4 clés, 4 ouvriers parallèles | ~1 bloc / 40 s |
| 10 clés, pipeline complet | ~1 bloc / 25–30 s |

*(Estimations indicatives, dépendent de la latence Agnes et de la taille des blocs.)*

---

## 🧭 Roadmap

- [ ] Support de plusieurs formats d'entrée (Markdown, PDF, DOCX)
- [ ] Export des résultats en Markdown / PDF
- [ ] Historique des versions d'un même bloc (diff)
- [ ] Agent « contradicteur » pour renforcer la robustesse
- [ ] Interface de comparaison côte à côte
- [ ] Docker Compose pour déploiement 1-clic

---

## 🤝 Contribution

Les PR sont bienvenues ! Pour les changements majeurs, ouvrez d'abord une *issue* pour en discuter.

```bash
# Fork, branche, code, test, PR
git checkout -b feature/mon-ajout
git commit -m "feat: ajout de X"
git push origin feature/mon-ajout
```

---

## 📄 Licence

MIT — voir [LICENSE](LICENSE).

---

## 🙏 Remerciements

- **Agnes AI** pour l'API LLM
- **La France insoumise** pour le programme source (`programme.txt`)
- Tous les contributeurs qui testent, débuggent et améliorent ce pipeline

---

## 📬 Contact

- Auteur : *(à remplir)*
- Issues : [GitHub Issues](https://github.com/<votre-user>/programme-pipeline/issues)

---

<p align="center">
  <i>« Une autre vie est possible, à condition de la vouloir ensemble. »</i><br>
  <sub>— Pipeline Agnes AI, v1.0</sub>
</p>
```

---

### 📝 Notes pour toi

- Remplace `<votre-user>` par ton pseudo GitHub dans les URLs.
- Ajoute un fichier `LICENSE` (MIT) à côté si tu publies.
- Si tu veux, je peux aussi te générer un `.gitignore` (pour exclure `programme.db` et `programme.txt` si tu ne veux pas les publier) et un `LICENSE` MIT prêt à l'emploi. Dis-moi 👍
