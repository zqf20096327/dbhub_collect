# Student Management REST API

A RESTful backend API for managing student records, built with Node.js, Express.js, `mysql2`, `dotenv`, `cors`, and `nodemon`, backed by TiDB Cloud (MySQL).

## Tech Stack

- **Runtime & Framework:** Node.js, Express.js
- **Database:** TiDB Cloud (`student_management_db`, `students` table)
- **Driver & Utilities:** `mysql2`, `dotenv`, `cors`, `nodemon`

## Project Structure

```text
student-management-api/
├── config/
│   └── db.js
├── controllers/
│   └── studentController.js
├── routes/
│   └── studentRoutes.js
├── server.js
├── package.json
├── .gitignore
└── README.md
