# Personal Expense Tracker

A full-stack expense tracking application built to manage personal expenses with real-time database storage.

## Live Demo
- **Frontend:** https://personal-expense-tracker-virid-six.vercel.app/
- **Backend API:** https://personal-expense-tracker-1-nyes.onrender.com/api/expenses
  
## Live Application
[Click here to open Personal Expense Tracker](https://personal-expense-tracker-virid-six.vercel.app/)
- 
## Application Preview

![Expense Tracker Dashboard](dashboard.png)

## Features
- Add new expenses
- View all expenses
- Edit existing expenses
- Delete expenses
- Search and filter expenses by category and title
- Persistent data storage using TiDB Cloud

## Tech Stack

**Frontend**
- React
- TypeScript
- Vite

**Backend**
- Java
- Spring Boot
- Spring Data JPA
- REST APIs

**Database**
- TiDB Cloud (MySQL compatible)

**Deployment**
- Vercel (Frontend)
- Render (Backend)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/expenses` | Fetch all expenses |
| POST | `/api/expenses` | Add an expense |
| PUT | `/api/expenses/{id}` | Update an expense |
| DELETE | `/api/expenses/{id}` | Delete an expense |
| GET | `/api/expenses/search/category` | Search by category |
| GET | `/api/expenses/search/title` | Search by title |

## Project Structure

```text
personal-expense-tracker/
├── frontend/
└── backend/
    └── src/
        └── main/
            └── java/
```

## Future Improvements
- User authentication
- Monthly expense reports
- Data visualization and analytics
- Budget management

## Author
**Anisha Kumari**

GitHub: https://github.com/anisha-swe
