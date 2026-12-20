# Employee Management System (EMS)

A full-stack Employee Management System developed using Java, Spring Boot, React.js and MySQL. The application provides an interface to manage employee and department records, monitor workforce information and perform common administrative operations.

## Features

### Dashboard
- Displays total employees and departments.
- Calculates average salary and total salary expenditure.
- Visualizes department-wise workforce distribution.
- Displays workforce insights and recent employee records.
- Refreshes dashboard data from the backend.
- Provides quick navigation to employee and department management.

### Employee Management
- Add, view, edit and delete employee records.
- Assign employees to departments.
- Search employees by name, email, designation and department.
- Filter employees by department.
- Sort employees by salary.
- View detailed employee profiles.
- Export employee records to CSV.

### Department Management
- Add, view, edit and delete departments.
- Search departments by name and description.
- Manage department information.
- Prevent invalid operations through application validation and backend error handling.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML5, CSS3, Bootstrap |
| Backend | Java 21, Spring Boot, Spring Data JPA |
| Database | MySQL |
| API Communication | REST APIs, Axios |
| Routing | React Router |
| Charts | Recharts |
| Icons | Lucide React |
| Notifications | React Hot Toast |
| Development Tools | VS Code, Postman, MySQL Workbench |
| Build Tools | Maven, Vite, npm |

## Application Architecture

The application follows a layered backend architecture and a component-based frontend structure.

```text
                 React.js Frontend
                        |
                  Axios / REST API
                        |
                Spring Boot Backend
                        |
              REST Controllers
                        |
                  Service Layer
                        |
                Repository Layer
                        |
                    MySQL
```

### Backend Layers

- **Controller:** Handles HTTP requests and API responses.
- **Service:** Contains application business logic.
- **Repository:** Communicates with the MySQL database using Spring Data JPA.
- **Entity:** Represents database entities such as Employee and Department.
- **DTO:** Transfers request and response data.
- **Exception Handling:** Handles application errors and invalid requests.

## Live Demo

Employee Management System (EMS) is deployed and accessible online.

- **Frontend:** [Open Live Application](https://employee-management-system-jet-chi.vercel.app/)
- **Backend API:** [Spring Boot REST API](https://ems-backend-ta11.onrender.com/api/employees)
- **GitHub Repository:** [Employee-Management-System](https://github.com/anushaghosh05/Employee-Management-System)

## Deployment Architecture

The application uses a cloud-based deployment architecture:

| Component | Technology | Hosting |
|---|---|---|
| Frontend | React.js, Vite, Bootstrap | Vercel |
| Backend | Java 21, Spring Boot | Render |
| Database | MySQL-compatible TiDB | TiDB Cloud |
| Version Control | Git, GitHub | GitHub |

```text
             User
               |
               v
       React.js Frontend
            (Vercel)
               |
               | REST API
               v
      Spring Boot Backend
            (Render)
               |
               | JDBC / Hibernate
               v
        TiDB Cloud Database
          (MySQL Compatible)

## Project Structure

```text
Employee-Management-System/
│
├── ems-backend/
│   └── src/
│       └── main/
│           └── java/
│               └── com/ems/
│                   ├── controller/
│                   ├── service/
│                   ├── repository/
│                   ├── entity/
│                   ├── dto/
│                   └── exception/
│
├── ems-frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── .env.example
│   └── package.json
│
└── README.md
```

## Prerequisites

Install the following before running the application:

- Java Development Kit (JDK) 21
- Node.js and npm
- MySQL Server
- MySQL Workbench (optional)
- Git

## Database Setup

1. Start your MySQL server.
2. Open MySQL Workbench.
3. Create the database:

```sql
CREATE DATABASE ems_db;
```

4. Configure the backend database connection using your local MySQL username and password.
5. Start the Spring Boot backend. Ensure the application's JPA configuration creates or updates the required tables.

**Important:** Never upload your actual database password or other credentials to GitHub.

## Backend Setup

Open PowerShell:

```powershell
cd ems-backend
```

Run the Spring Boot application:

```powershell
.\mvnw.cmd spring-boot:run
```

Backend base URL:

```text
http://localhost:8080
```

## Frontend Setup

Open another PowerShell terminal:

```powershell
cd ems-frontend
```

Install dependencies:

```powershell
npm install
```

Create a `.env` file in the frontend directory:

```env
VITE_API_BASE_URL=http://localhost:8080/api
```

Start the frontend:

```powershell
npm run dev
```

Open the application:

```text
http://localhost:5173
```

## REST API Endpoints

### Employee APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/employees` | Add employee |
| GET | `/api/employees` | Get all employees |
| GET | `/api/employees/{id}` | Get employee by ID |
| PUT | `/api/employees/{id}` | Update employee |
| DELETE | `/api/employees/{id}` | Delete employee |

### Department APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/departments` | Add department |
| GET | `/api/departments` | Get all departments |
| GET | `/api/departments/{id}` | Get department by ID |
| PUT | `/api/departments/{id}` | Update department |
| DELETE | `/api/departments/{id}` | Delete department |

## Testing

The application has been manually tested for:

- Employee CRUD operations.
- Department CRUD operations.
- Employee profile viewing.
- Search, department filtering and salary sorting.
- CSV export.
- Dashboard calculations and charts.
- Dashboard quick actions.
- Form validation and error handling.
- Responsive layouts across desktop, tablet and mobile screen sizes.

## Future Enhancements

- User authentication and role-based access control.
- Employee attendance management.
- Leave management.
- Advanced reporting and analytics.
- Payroll management.

## Author

**Anusha Ghosh**

B.Tech – Information Technology  
Asansol Engineering College | 2027 Batch

- GitHub: [anushaghosh05](https://github.com/anushaghosh05)
- LinkedIn: [Anusha Ghosh](https://www.linkedin.com/in/anusha-ghosh-7a027628b/)

---

*Developed as a full-stack application to demonstrate Java backend development, REST API integration, database management and React.js frontend development.*