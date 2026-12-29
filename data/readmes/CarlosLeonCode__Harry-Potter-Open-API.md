<div align="center">

<img width="400" height="400" alt="hp-open-api" src="https://github.com/user-attachments/assets/b3fe247d-b64f-4e29-a4d3-38169d6a3e22" />

<br /> 

![railsVersion](https://img.shields.io/badge/Ruby%20on%20Rails-v8.1.4-CC0000?style=for-the-badge&logo=ruby-on-rails&logoColor=white)
![rubyVersion](https://img.shields.io/badge/Ruby-v3.4.11-CC342D?style=for-the-badge&logo=ruby&logoColor=white)
<br/>

<img alt="GitHub last commit" src="https://img.shields.io/github/last-commit/CarlosLeonCode/harry_potter_open_api?style=for-the-badge&color=blueviolet">
<img alt="GitHub Release Date" src="https://img.shields.io/github/release-date/CarlosLeonCode/harry_potter_open_api?style=for-the-badge&color=blueviolet">

<br />
<br />

# ⚡ Harry Potter Open API

**A RESTful OPEN API for the Wizarding World.**  
Access data about characters, creatures, schools, and houses through a simple JSON interface.

[View Documentation](https://harry-potter-open-api-ff4c7a51ed23.herokuapp.com/docs) • [Report Bug](https://github.com/CarlosLeonCode/harry_potter_open_api/issues) • [Request Feature](https://github.com/CarlosLeonCode/harry_potter_open_api/issues)

</div>

---

# 📜 Documentation

### Base URL
```http
https://harry-potter-open-api-ff4c7a51ed23.herokuapp.com
```

### Interactive Reference

- Browse the API in Scalar at [`/docs`](https://harry-potter-open-api-ff4c7a51ed23.herokuapp.com/docs). It offers both versions; **v2 is the default and the recommended one**.
- OpenAPI sources served by the app: [`/openapi-v2.yaml`](https://harry-potter-open-api-ff4c7a51ed23.herokuapp.com/openapi-v2.yaml) (v2) and [`/openapi.yaml`](https://harry-potter-open-api-ff4c7a51ed23.herokuapp.com/openapi.yaml) (v1).
- The checked-in OpenAPI files are the documentation source of truth, alongside `config/routes.rb`.

### Endpoints (v2, recommended)

All responses are [JSON:API](https://jsonapi.org/). `{id}` accepts the numeric id or the slug. Collections accept `include`, `filter[...]`, `sort` and `page[number]`/`page[size]`.

| Endpoint | Includes | Filters | Sorts |
| --- | --- | --- | --- |
| `GET /api/v2/health` | - | - | - |
| `GET /api/v2/genders`, `/api/v2/genders/{id}` | `people` | `name` | `id`, `name` |
| `GET /api/v2/schools`, `/api/v2/schools/{id}` | `school_houses` | `name` | `id`, `name` |
| `GET /api/v2/schools/{id}/houses` | `school`, `people` | `school` | `id`, `name` |
| `GET /api/v2/school_houses`, `/api/v2/school_houses/{id}` | `school`, `people` | `school` | `id`, `name` |
| `GET /api/v2/school_houses/{id}/people` | `gender`, `school_house`, `school_house.school` | `name`, `school_house`, `school`, `gender`, `occupation` | `id`, `name`, `lastname`, `occupation` |
| `GET /api/v2/people`, `/api/v2/people/{id}`, `/api/v2/people/students` | `gender`, `school_house`, `school_house.school` | `name`, `school_house`, `school`, `gender`, `occupation` | `id`, `name`, `lastname`, `occupation` |
| `GET /api/v2/creatures`, `/api/v2/creatures/{id}` | none (any `include` is a 400) | `name`, `mortality`, `related_to` | `id`, `name`, `mortality`, `related_to` |

v1 (`/api/v1/...`) keeps working unchanged with its original contract (`genres`, `ocupation`, flat `genre`/`school_house` strings).

### Migrating from v1 to v2

| v1 | v2 |
| --- | --- |
| `/api/v1/...` | `/api/v2/...` (same paths otherwise) |
| `/api/v1/genres`, type `genre` | `/api/v2/genders`, type `gender` |
| Person attribute `ocupation` | `occupation` |
| Person attributes `genre` / `school_house` (name strings) | Removed; use `relationships.gender` / `relationships.school_house` with `include=gender,school_house` |
| Person relationship `genre` | `gender` |
| `id` repeated inside `attributes` | Only the top-level resource `id` |
| `include=genre` | `include=gender` |
| `filter[genre]`, `filter[house]` | `filter[gender]`, `filter[school_house]` |
| - | `sort=occupation` (new) |
| `include` ignored on creatures | `include` on creatures returns `400` |
| - | Nullable enriched facts (new): person `species`, `alive`, `actor`; creature `classification` (`X`..`XXXXX`); school house `founder`, `ghost`, `colors`, `animal`, `head_of_house` |
| - | `filter[species]`, `filter[alive]`, `sort=species` on people; `filter[classification]`, `sort=classification` on creatures (new) |

<br />

# 🧙‍♂️ Contributing & Local Setup

We welcome all contributions: bug fixes, data contributions, and magical recommendations!

<details>
<summary><b>1. Fork & Clone</b></summary>
<br>

First, fork the project to your personal account. Then clone it:

```bash
git clone git@github.com:yourAccount/harry_potter_open_api.git
cd harry_potter_open_api
```
</details>

<details>
<summary><b>2. Dependencies & Database</b></summary>
<br>

Make sure you have the correct Ruby (see `.ruby-version`, currently 3.4.11) and Bundler (2.7.2) installed. Rails is 8.1.

1. **Configure Database:**  
   Create a `config/database.yml` file with your local settings.  
   [Use this guide for reference](https://gist.github.com/CarlosLeonCode/d63118433566714584d7140b0c086c19).

2. **Install Gems:**
   ```bash
   bundle install
   ```

3. **Setup Database:**
   ```bash
   rails db:create
   rails db:migrate
   ```
</details>

<details>
<summary><b>3. Import Magical Data (Seeding)</b></summary>
<br>

`public/data/data.xlsx` is the single source of truth for the API data. Import it with:

```bash
bundle exec rake hp_data:build   # or: rails db:seed (runs the same importer)
```
> *Note: The import is idempotent. Rows are upserted by natural key (name, or name + lastname for people), so rerunning it refreshes existing records instead of duplicating them.*
</details>

<details>
<summary><b>4. Run the Server</b></summary>
<br>

```bash
rails s
```
Access the API at `http://localhost:3000/api/v2/...` (v1 stays available at `/api/v1/...`)

Docs are available locally at `http://localhost:3000/docs`.

</details>

<details>
<summary><b>5. Rate Limits, Caching & Usage Metrics</b></summary>
<br>

- Requests under `/api/` are limited per IP, or per /64 network for IPv6 (default 300 per 5 minutes; `RATE_LIMIT_REQUESTS`, `RATE_LIMIT_PERIOD_SECONDS`, `RATE_LIMIT_ENABLED`). Over the limit you get `429` with `Retry-After`.
- Behind proxies with public addresses (e.g. CloudFront), list their ranges in `TRUSTED_PROXY_CIDRS` (comma-separated CIDRs) so that the limit applies to each client and not to the proxy.
- In production, set `ALLOWED_HOSTS` (comma-separated, `.example.com` includes subdomains) to the public hostnames, without scheme or path (add the port only if it is not 443); the app refuses to boot otherwise. When unset, any host is accepted and a warning is logged at boot.
- Successful responses are publicly cacheable (`HTTP_CACHE_MAX_AGE_SECONDS`, default 3600) and carry an `ETag`; send `If-None-Match` to get `304 Not Modified`.
- Anonymous daily usage metrics for every API version (no raw IPs stored, health checks not counted; `API_USAGE_TRACKING=false` disables them). Endpoints are labelled `people#index` for v1 and `v2/people#index` for v2:

```bash
bundle exec rake "api_usage:report[7]"   # top endpoints, statuses, latency, unique visitors per day
bundle exec rake "api_usage:prune[90]"   # delete metrics older than 90 days
```
</details>

<details>
<summary><b>6. Deploying with Docker (Render + Neon)</b></summary>
<br>

The `Dockerfile` builds a production image that runs on any container host. These steps use the free plans of [Render](https://render.com/docs/free) and [Neon](https://neon.com/docs/introduction/plans).

1. **Build and publish the image.** Keep `--platform`, also on Apple Silicon, and use a new tag for every release:
   ```bash
   docker build --platform linux/amd64 -t your-user/harry-potter-open-api:1 .
   docker push your-user/harry-potter-open-api:1
   ```

2. **Prepare the database.** Copy the *direct* connection string from Neon (the host without `-pooler`). Run this once, and again whenever the schema or `data.xlsx` changes:
   ```bash
   read -rs DATABASE_URL && export DATABASE_URL   # paste the string and press Enter
   docker run --rm --platform linux/amd64 -e DATABASE_URL -e SECRET_KEY_BASE_DUMMY=1 \
     your-user/harry-potter-open-api:1 bin/rails db:prepare hp_data:build
   ```

3. **Create the service.** In Render, create a Web Service from an existing image, pick the **Free** instance type, set the health check path to `/api/v2/health` and add these variables:

   | Variable | Value |
   | --- | --- |
   | `DATABASE_URL` | The same Neon connection string |
   | `SECRET_KEY_BASE` | The output of `openssl rand -hex 64` |
   | `ALLOWED_HOSTS` | The public hostname, e.g. `your-service.onrender.com` |
   | `TRUSTED_PROXY_CIDRS` | [Cloudflare's IPv4 and IPv6 ranges](https://www.cloudflare.com/ips/), comma-separated: Render receives traffic through Cloudflare |

A free instance sleeps after 15 minutes without traffic, and the next request waits for the app to boot (about a minute). To release a new version, publish a new tag and update the image in Render.
</details>

<br>

# 🔮 Roadmap / TO DO

- [ ] Add **Wizard Professions** model
- [ ] Add **Spells** model
- [ ] Add **Potions** model
- [ ] Add filtering and pagination

<br>

# 👏 Credits

Special thanks to these resources for keeping the magic alive:

*   **[Harry Potter Wiki](https://harrypotter.fandom.com/wiki/Main_Page)** - For the lore and information.
*   **[Wizards Unite Hub](https://wizardsunitehub.info/database/)** - For database resources.
*   **[Szokekiss Marton](https://www.deviantart.com/szokekissmarton/gallery/61235899/all-fantastic-beasts-from-the-original-book)** - For the amazing creature illustrations.

<br>

# 📚 Data Sources & Attribution

The enriched v2 facts (person species, alive status and actor; creature classification; school house founder, ghost, colors, animal and head of house) are sourced from the **[Harry Potter Fandom wiki](https://harrypotter.fandom.com)**, whose content is available under [CC BY-SA](https://creativecommons.org/licenses/by-sa/3.0/). Only factual values are used; no wiki prose is copied. A `null` value means the fact is unknown.

<br>

# 📃 License

This project is available as open source under the terms of the [MIT License](https://opensource.org/licenses/MIT).

# ☕ Support My Work

If this project bring you value, you can support me here:

[![☕ Support on Ko-fi](https://img.shields.io/badge/Support%20My%20Work%20on%20Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/carlosleoncode)
