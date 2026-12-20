# Employee Management System

A full-stack web application for managing employees, departments and designations. It has a glass-style, responsive website (HTML, CSS, JavaScript, Bootstrap 5) and a REST API (Node.js + SQLite) with secure JWT login.

Built for the **Internet Technology** coursework at iCET. The API endpoint names follow the iCET *FreeProject API* document (UserApp, EmployeeApp, EmployeeOnboarding).

**Live demo:** https://thivindu2005.github.io/Employee-Management-System/
(The online demo runs in *demo mode*: no server, data is kept in your own browser. Sign in with `admin@demo.com` / `admin123`.)

---

## Screenshots

### Login
![Login page](screenshots/login.png)

### Dashboard (employees, search, filter)
![Dashboard](screenshots/dashboard.png)

### Add / edit employee
![Add employee form](screenshots/add-employee.png)

### Departments and designations
![Departments page](screenshots/departments.png)

<!-- Optional demo GIF: save it as docs/screenshots/demo.gif, then remove this comment line and the closing arrow on the next line.
![Demo](docs/screenshots/demo.gif)
-->

---

## Features

- **Secure sign-in** with JWT access tokens and refresh tokens (expired tokens are renewed automatically)
- **Dashboard** with summary cards: total employees, departments, permanent staff, monthly payroll
- **Employee management**: add, edit and delete employees
- **Search** by name or email and **filter** by employee type (Permanent, Contract, Part-time)
- **Departments page**: add, rename and delete departments and the designations under each
- **Validation** in the browser and on the server (required fields, 10-digit phone, unique email, designation must belong to the chosen department)
- **Demo mode**: works without a server (data stored in the browser) for quick previews
- **Automated tests**: 38 API tests (`npm test`)

## Tech stack

| Area | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript (ES6+), Bootstrap 5 |
| Backend | Node.js 22.13+ (no npm dependencies) |
| Database | SQLite (Node's built-in `node:sqlite`) |
| Security | JWT (HS256), refresh tokens, scrypt password hashing, login rate limiting, parameterised SQL |
| Tools | Git, GitHub, GitHub Actions, GitHub Pages, Render |

---

## Getting started

### 1. Prerequisites

- **Node.js 22.13 or newer** (https://nodejs.org, choose the LTS version). Check with:
  ```bash
  node -v
  ```
- **Git** (optional, only if you want to clone). You can also download a ZIP.

### 2. Get the code

**Option A: clone with Git**
```bash
git clone https://github.com/Thivindu2005/Employee-Management-System.git
cd Employee-Management-System
```

**Option B: download a ZIP**
1. On the GitHub page click **Code** then **Download ZIP**.
2. Extract the ZIP and open the extracted folder in a terminal (or in VS Code).

### 3. Start the project

There is nothing to install (no `npm install` needed).

```bash
npm start
```

On Windows PowerShell, if you see *"running scripts is disabled"*, use:
```powershell
npm.cmd start
```

You should see:
```
Listening on port 3000  ->  http://localhost:3000
```

### 4. Open it

Go to **http://localhost:3000** and sign in:

| Email | Password |
|---|---|
| `admin@demo.com` | `admin123` |

These default credentials are only for running on your own computer. The first start also creates a database (`data/app.db`) with sample departments and two sample employees.

### 5. Run the tests (optional)

```bash
npm test
```
Expected result: `38 passed, 0 failed`.

### Stopping and resetting

- Stop the server with `Ctrl + C`.
- To reset all data, stop the server, delete the `data` folder, and run `npm start` again.

---

## Project structure

```
Employee-Management-System/
├── public/                 Website (served by the server)
│   ├── index.html          Login page
│   ├── dashboard.html      Employees dashboard
│   ├── departments.html    Departments and designations
│   ├── css/style.css       Glass-style design
│   └── js/
│       ├── api.js          API client (requests, token refresh, demo data)
│       ├── login.js        Login page logic
│       ├── app.js          Dashboard logic
│       └── departments.js  Departments page logic
├── server/
│   ├── server.js           REST API + static file server + SQLite
│   └── test.js             Automated API tests
├── docs/screenshots/       Images used in this README
├── .github/workflows/      GitHub Pages demo deployment
├── package.json
└── render.yaml             Render deployment settings
```

## How it works

```
Browser (HTML + CSS + JS)  --fetch / JSON-->  server.js (REST API)  -->  SQLite (data/app.db)
```

1. The user signs in and the server returns a JWT access token and a refresh token.
2. The browser sends the token in the `Authorization: Bearer <token>` header with every request.
3. When the token expires, the website silently gets a new one using the refresh token.

**Demo mode vs real mode:** if the site is opened as a file (`file://`) or from GitHub Pages (`github.io`), there is no API server, so the app stores data in the browser's `localStorage`. When served by `server.js` (localhost or a hosted server), it uses the real API and database.

## API overview

All endpoints are under `/api`. Everything except login, registration, refresh, logout and health needs a valid `Authorization: Bearer <token>` header.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/UserApp/login` | Sign in, returns token and refresh token |
| POST | `/UserApp/CreateNewUser` | Register a user |
| POST | `/UserApp/refresh` | Get a new token using a refresh token |
| POST | `/UserApp/logout` | Revoke a refresh token |
| GET | `/EmployeeApp/GetEmployees` | List employees |
| POST | `/EmployeeApp/CreateEmployee` | Add an employee |
| PUT | `/EmployeeApp/UpdateEmployee?id=` | Update an employee |
| DELETE | `/EmployeeApp/DeleteEmployee?id=` | Delete an employee |
| GET | `/EmployeeApp/GetDepartments` | List departments |
| GET | `/EmployeeApp/GetDesignationsByDeptId?deptId=` | List designations of a department |
| POST | `/EmployeeOnboarding/CreateNewMaster` | Add a department or designation |
| POST | `/EmployeeOnboarding/UpdateMaster?id=` | Rename a department or designation |
| DELETE | `/EmployeeOnboarding/DeleteMasterById?id=` | Delete a department or designation |
| GET | `/health` | Health check |

> The endpoint names follow the iCET FreeProject API document. The server and the response fields are my own implementation, because the original API address was not available.

## Configuration (environment variables)

All optional on your own computer. Some are required in production.

| Variable | Default | Description |
|---|---|---|
| `PORT` | `3000` | Port to listen on |
| `NODE_ENV` | | Set to `production` to enable strict checks |
| `JWT_SECRET` | dev value | **Required in production.** Secret used to sign tokens (16+ random characters) |
| `ADMIN_EMAIL` / `ADMIN_PASSWORD` | `admin@demo.com` / `admin123` | **Required in production.** First admin account |
| `DB_PATH` | `./data/app.db` | SQLite file location |
| `SEED_DEMO_DATA` | `true` | Set to `false` to skip the sample data |
| `ACCESS_TOKEN_MINUTES` | `30` | Lifetime of access tokens |

Never commit real secrets. The `.gitignore` already excludes `data/` and `.env`.

## Deployment

- **GitHub Pages (demo only):** a workflow in `.github/workflows/pages.yml` publishes the `public/` folder. In the repository go to *Settings > Pages* and set *Source* to *GitHub Actions*.
- **Render (full app with API and database):**
  1. Create a *Web Service* from this repository.
  2. Build command `npm install`, start command `npm start`.
  3. Add environment variables: `NODE_ENV=production`, `NODE_VERSION=22`, `JWT_SECRET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`.

  On Render's free plan the service sleeps after inactivity and the filesystem is reset on restart, so the database resets (the admin user and sample data are recreated automatically).

## Troubleshooting

| Problem | Solution |
|---|---|
| `Request failed (405)` on login | You opened the site with a static server such as VS Code Live Server. Run `npm start` and use `http://localhost:3000` |
| `address already in use` | Port 3000 is taken. Stop the other server or run with `PORT=4000` |
| `Cannot find module 'node:sqlite'` | Node.js is too old. Install version 22.13 or newer |
| PowerShell says scripts are disabled | Use `npm.cmd start`, or run the commands in Git Bash |
| Page looks unstyled | Bootstrap and fonts load from the internet. Check your connection |

## Author

**Thivindu2005** - https://github.com/Thivindu2005
