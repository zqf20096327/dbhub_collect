# Docker Templates 4 Beginners!

A curated collection of some ready-to-use Docker Compose starter templates for local development. Pick a stack, run command, and start building.

## Available Templates

| Template | Description | Ports |
| --- | --- | --- |
| [`postgres-pgadmin`](./postgres-pgadmin) | PostgreSQL 16 database + pgAdmin 4 web UI | `5432`, `5050` |
| [`node-express-postgres`](./node-express-postgres) | Node.js (Express) API + PostgreSQL 16 database with healthchecks | `3000`, `5432` |
| [`fastapi-starter`](./fastapi-starter) | Minimal Python FastAPI REST API with hot reload | `8000` |
| [`nginx-static-site`](./nginx-static-site) | Lightweight Nginx Alpine web server for static sites & WebGL | `8080` |
| [`django-postgresql`](./django-postgresql) | Minimal Django 5.1 web app with PostgreSQL 16 database | `8000` |

## Start

1. Clone this repository:
   ```bash
   git clone https://github.com/Casz4/Docker-templates-4-beginners-.git
   cd Docker-templates-4-beginners-
   ```
2. Navigate to any template folder and check its `README.md`:
   ```bash
   cd fastapi-starter
   docker compose up --build -d
   ```

## Contributing

Want to share your favorite starter template (Node.js, Redis, MongoDB, Telegram bots, etc.)? Contributions are super welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a Pull Request.

## License

MIT
