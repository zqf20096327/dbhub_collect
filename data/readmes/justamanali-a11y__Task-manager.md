# Task Manager API

A beginner-friendly REST API built with Node.js, Express and MySQL.

## Features

- Create, read, update and delete tasks
- Search tasks by title or description
- Filter tasks by status
- Task priority: Low, Medium, High
- Prepared SQL statements to safely pass user input
- Basic request validation and centralized error handling

## 1. Requirements

- Node.js and npm
- MySQL Server 8+
- MySQL Workbench (optional; MySQL command line also works)
- Postman (recommended for API testing)

## 2. Install dependencies

Open a terminal in this project folder:

```bash
npm install
```

## 3. Create the database

### Option A: MySQL Workbench

Open `database/schema.sql` in Workbench and execute the script.

### Option B: MySQL Command Line

From the project root, run:

```bash
mysql -u root -p < database/schema.sql
```

If `mysql` is not recognized in Git Bash, use the MySQL Command Line Client from the Start Menu or run the script in Workbench.

Verify in MySQL:

```sql
USE task_manager;
SHOW TABLES;
SELECT * FROM tasks;
```

## 4. Configure environment variables

Copy `.env.example` and rename the copy to `.env`.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On Git Bash:

```bash
cp .env.example .env
```

Open `.env` and enter your local MySQL password in `DB_PASSWORD`. Do not share this password or commit `.env` to GitHub.

## 5. Start the server

Development mode (auto-restarts when files change):

```bash
npm run dev
```

Or normal mode:

```bash
npm start
```

Open `http://localhost:3000` in your browser. You should see a JSON welcome message.

## 6. API endpoints

Base URL: `http://localhost:3000`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check server health |
| GET | `/api/tasks` | Get all tasks |
| GET | `/api/tasks/:id` | Get one task |
| POST | `/api/tasks` | Create a task |
| PUT | `/api/tasks/:id` | Update a task |
| DELETE | `/api/tasks/:id` | Delete a task |

### Get tasks

`GET http://localhost:3000/api/tasks`

Optional filters:

- `GET /api/tasks?status=Pending`
- `GET /api/tasks?search=SQL`
- `GET /api/tasks?status=Pending&search=SQL`

### Create a task

`POST http://localhost:3000/api/tasks`

Set header `Content-Type: application/json` and send:

```json
{
  "title": "Complete Node.js practice",
  "description": "Build and test REST APIs",
  "status": "Pending",
  "priority": "High"
}
```

Allowed statuses: `Pending`, `In Progress`, `Completed`.

Allowed priorities: `Low`, `Medium`, `High`.

### Update a task

`PUT http://localhost:3000/api/tasks/1`

```json
{
  "status": "In Progress",
  "priority": "High"
}
```

### Delete a task

`DELETE http://localhost:3000/api/tasks/1`

## Troubleshooting

- **Access denied for user root:** check `DB_USER` and `DB_PASSWORD` in `.env`.
- **Unknown database:** execute `database/schema.sql` first.
- **ECONNREFUSED:** make sure MySQL Server service is running.
- **Port already in use:** change `PORT` in `.env`.

## Folder structure

```text
task-manager/
├── config/
│   └── db.js
├── controllers/
│   └── taskController.js
├── database/
│   └── schema.sql
├── models/
│   └── taskModel.js
├── routes/
│   └── taskRoutes.js
├── .env.example
├── .gitignore
├── package.json
├── README.md
└── server.js
```
