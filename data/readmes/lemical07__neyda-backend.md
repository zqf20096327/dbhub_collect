# NEYDA — Backend (API REST)

Sistema de Gestión Clínica (**NEYDA**) para clínica privada en Guatemala. Este repositorio contiene la API REST que gestiona autenticación JWT, pacientes, citas sin traslapes, historial clínico con medicamentos y resumen diario con datos reales.

> ¿Buscas la guía de uso diario para la enfermera y los médicos? Consulta el **[Manual de Usuario](MANUAL_USUARIO.md)**.

---

## Stack tecnológico

- **Runtime:** Node.js (`>= 18`)
- **Framework:** Express.js
- **Base de datos:** MySQL / TiDB Cloud (`mysql2`, queries parametrizadas sin ORM, SSL habilitado)
- **Seguridad:** `bcrypt`, `jsonwebtoken` (HS256), `helmet`, `cors`, `express-rate-limit`
- **Pruebas:** Jest + Supertest
- **Deploy:** Render (`server.js` en raíz)

---

## Requisitos previos

- **Node.js 18 o superior** y **npm**
- Una base de datos **TiDB Cloud** o **MySQL 8 local** (directo o con Docker)

---

## Guía del desarrollador: levantar y probar en local

### 1. Instalar dependencias

```bash
npm install
```

### 2. Configurar variables de entorno (`.env`)

Copia la plantilla `.env.example` (nunca subas `.env` a Git):

```bash
# Linux / macOS / Git Bash
cp .env.example .env
```

```powershell
# Windows PowerShell
Copy-Item .env.example .env
```

Edita `.env` con tus datos de base de datos y tu secreto JWT:

| Variable | Obligatoria | Descripción | Valor por defecto en `.env.example` |
|---|:---:|---|---|
| `PORT` | No | Puerto donde escucha la API | `3000` |
| `NODE_ENV` | No | `development` (local) o `production` (Render) | `development` |
| `DB_HOST` | Sí | Host de TiDB Cloud o `127.0.0.1` en MySQL local | `gateway01.us-east-1.prod.aws.tidbcloud.com` |
| `DB_PORT` | No | `4000` (TiDB Cloud) o `3306` (MySQL local) | `4000` |
| `DB_USER` | Sí | Usuario de la base de datos | `<usuario-tidb>` |
| `DB_PASSWORD` | Sí* | Contraseña de la BD (*vacía solo si MySQL local no tiene clave) | `<restablecer-en-tidb-cloud>` |
| `DB_NAME` | Sí | Nombre de la base de datos | `neyda_clinic` |
| `DB_SSL` | No | `true` para TiDB Cloud · `false` para MySQL local | `true` |
| `JWT_SECRET` | Sí | Clave secreta para firmar tokens (**mínimo 32 caracteres**) | `<min-32-chars...>` |
| `JWT_EXPIRES_IN` | No | Duración de la sesión JWT | `8h` |
| `FRONTEND_URL` | No | Orígenes permitidos por CORS (separados por coma) | `http://127.0.0.1:5500,http://localhost:5500,https://neyda-clinic.app` |
| `LOGIN_RATE_LIMIT_MAX` | No | Intentos fallidos de login cada 15 min | `10` |
| `API_RATE_LIMIT_MAX` | No | Peticiones generales cada 15 min | `300` |

> **Nota sobre CORS:** `.env.example` ya incluye por defecto los orígenes locales de **Go Live** (`http://127.0.0.1:5500` y `http://localhost:5500`) y producción (`https://neyda-clinic.app`). En modo `development` también se aceptan otros puertos locales de `localhost`/`127.0.0.1`.

### 3. Crear la base de datos y cargar los usuarios iniciales

Ejecuta estos dos scripts SQL en orden (en el **SQL Editor de TiDB Cloud** o en tu **MySQL local**):

1. [`database/schema.sql`](database/schema.sql) — crea `neyda_clinic` y las tablas `usuarios`, `pacientes`, `citas`, `consultas` y `medicamentos`.
2. [`database/seed.sql`](database/seed.sql) — inserta 1 enfermera (`admin`) y 2 médicos (`medico`) con contraseñas hasheadas con `bcrypt`.

#### Credenciales iniciales de prueba (`database/seed.sql`, sin hashear)

| Rol | Correo | Contraseña (solo desarrollo) |
|---|---|---|
| `admin` (Enfermera) | `enfermera@neyda.test` | `Neyda2026!` |
| `medico` (Dr. Uno) | `medico1@neyda.test` | `Neyda2026!` |
| `medico` (Dra. Dos) | `medico2@neyda.test` | `Neyda2026!` |

Para regenerar `database/seed.sql` con otra contraseña antes de producción:

```powershell
$env:SEED_PASSWORD="TuClaveSegura2026!"; npm run db:seed
```

### 4. Levantar el servicio backend

```bash
# Desarrollo (reinicia automáticamente al editar código; si cambias .env, reinícialo con Ctrl+C)
npm run dev

# Producción
npm start
```

### 5. Abrir y verificar el servicio en local

Después de ejecutar `npm run dev`, realiza estas **dos verificaciones**:

1. **Verificar la API y la base de datos** abriendo en tu navegador:
   ```text
   http://localhost:3000/neyda/health
   ```
   Debe responder:
   ```json
   { "ok": true, "servicio": "neyda-backend", "baseDatos": "conectada" }
   ```
2. **Abrir la aplicación web (`neyda-frontend`)** con **Go Live** en VS Code (o `npx serve -l 5500 .` dentro de `neyda-frontend`) y entrar en tu navegador a:
   ```text
   http://127.0.0.1:5500
   ```
   El frontend se conectará automáticamente a `http://localhost:3000/neyda`.

---

## Pruebas antes de desplegar

Ejecuta la suite automatizada completa:

```bash
npm test
```

Verifica autenticación JWT, logout revocable, `403` sin token, control de roles (`medico` bloqueado para crear pacientes), CRUD de pacientes con DPI único, traslapes de citas, consultas con medicamentos, dashboard, CORS y cabeceras de seguridad.

---

## Endpoints principales (`/neyda/*`)

| Módulo | Rutas | Acceso |
|---|---|---|
| **Salud** | `GET /neyda/health` | Público |
| **Auth** | `POST /neyda/auth/login`, `POST /neyda/auth/logout`, `GET /neyda/auth/me` | Login público; resto con JWT |
| **Pacientes** | `GET /neyda/pacientes`, `GET /:id`, `POST /`, `PUT /:id`, `DELETE /:id`, `PATCH /:id/reactivar` | Lectura: ambos · Escritura: solo `admin` |
| **Citas** | `GET /neyda/citas`, `GET /:id`, `POST /`, `PUT /:id`, `PATCH /:id/cancelar`, `PATCH /:id/completar` | Crear/editar/cancelar: `admin` · Completar: `medico` |
| **Médicos** | `GET /neyda/usuarios/medicos` | `admin` y `medico` |
| **Historial** | `GET /neyda/pacientes/:id/historial`, `GET /neyda/consultas`, `GET /neyda/consultas/:id`, `POST /neyda/consultas` | Lectura: ambos · Registrar: solo `medico` |
| **Dashboard** | `GET /neyda/dashboard/resumen?fecha=AAAA-MM-DD` | `admin` (clínica) · `medico` (propio) |

---

## Estructura del proyecto

```text
neyda-backend/
├── database/
│   ├── schema.sql          # Esquema SQL definitivo (TiDB / MySQL)
│   ├── seed.sql            # Usuarios iniciales (1 admin + 2 médicos)
│   └── generar-seed.js     # Script para regenerar hashes bcrypt del seed
├── src/
│   ├── config/             # env.js, db.js (SSL), token-revocados.js
│   ├── controllers/        # Lógica de negocio por módulo
│   ├── middlewares/        # auth.js, role-guard.js, rate-limiter.js, validaciones.js, error-handler.js
│   ├── models/             # Consultas SQL parametrizadas (mysql2)
│   ├── routes/             # Definición de rutas /neyda/*
│   └── app.js              # Configuración de Express y CORS
├── tests/                  # Suite Jest + Supertest
├── .env.example            # Plantilla de variables de entorno
├── render.yaml             # Configuración de despliegue en Render
├── server.js               # Punto de entrada
└── MANUAL_USUARIO.md       # Guía para enfermera y médicos
```

---

## Despliegue en producción (Render + TiDB Cloud)

1. Verifica que `npm test` pase en verde y que probaste el flujo completo en local.
2. Integra `dev` en `main` y sube a GitHub (`git push origin dev` y `git push origin main`).
3. En **TiDB Cloud**, ejecuta `database/schema.sql` y carga los usuarios reales de la clínica con contraseñas fuertes.
4. En **Render**, crea el Web Service conectado a la rama `main` (el archivo [`render.yaml`](render.yaml) ya define la configuración):
   - **Build Command:** `npm install`
   - **Start Command:** `npm start`
   - **Health Check Path:** `/neyda/health`
   - **Variables de entorno:** `NODE_ENV=production`, `DB_HOST`, `DB_PORT=4000`, `DB_USER`, `DB_PASSWORD`, `DB_NAME=neyda_clinic`, `DB_SSL=true`, `JWT_SECRET` (mín. 32 chars) y `FRONTEND_URL=https://neyda-clinic.app`.
5. Abre `https://<tu-servicio>.onrender.com/neyda/health` y confirma `"baseDatos": "conectada"`.

---

## Flujo de ramas

- `main` → producción
- `dev` → desarrollo e integración
- `feature/*` → desarrollo por módulo integrado hacia `dev`
