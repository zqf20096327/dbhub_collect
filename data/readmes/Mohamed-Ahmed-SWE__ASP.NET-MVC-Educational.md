# ASP.NET-MVC-Educational
This is an educational web application built using **ASP.NET MVC (.NET Core)**, designed to demonstrate key web development concepts using a full-stack approach.

Built during my IT training at MCV (August to September 2024).

## Project Overview
- In this project, I implemented full CRUD operations (Create, Read, Update, Delete) for the following entities:

- Students

- Enrollments

- Courses

- Departments

- User Roles (role management and assignment)

- **I used ASP.NET MVC to build the web application, with a clean layout and responsive design.
Role-based access is implemented — admin users can manage departments, courses, students, and enrollments, while regular users can view their personal student details.
The layout supports Dark Mode, Toastr notifications, and a personalized student dashboard via email.**

## Demo video


https://github.com/user-attachments/assets/2ee2fdd6-2bbc-43e5-9f65-2a13cf75c826


[Watch the demo](docs/demo.mp4) (computer voice and captions).

## Technologies
C#, ASP.NET Core MVC (.NET 8), Entity Framework Core, SQL Server, ASP.NET Core Identity, Bootstrap, jQuery and Toastr.

## How it works
```mermaid
flowchart LR
    B[Browser] --> C[MVC controllers]
    B --> I[ASP.NET Core Identity<br/>login, roles, lockout]
    C --> V[Razor views]
    C --> E[Entity Framework Core]
    I --> E
    E --> D[(SQL Server)]
```

## How to run
You need the [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0) and SQL Server.

1. Clone the project and open its folder.
   ```bash
   git clone https://github.com/Mohamed-Ahmed-SWE/ASP.NET-MVC-Educational.git
   cd ASP.NET-MVC-Educational/education
   ```
2. Save your database connection and the first admin account. These commands keep them outside the project files.
   ```bash
   dotnet user-secrets set "ConnectionStrings:MyConnection" "Server=YOUR_SERVER;User Id=YOUR_USER;Password=YOUR_PASSWORD;Database=Education;TrustServerCertificate=True"
   dotnet user-secrets set "Admin:Email" "YOUR_EMAIL"
   dotnet user-secrets set "Admin:Password" "YOUR_ADMIN_PASSWORD"
   ```
   The admin password needs at least 6 characters, with a capital letter, a small letter, a number and a symbol.
3. Start the website.
   ```bash
   dotnet run
   ```
4. Open the address shown in the terminal, then log in with the admin account.

The first run creates the database and adds sample departments, courses, students and enrollments.

**To see the student page:** register with `sara@example.com`, press the confirmation link on the next page, then log in. The email of the account must match the email of a student.

This is a learning project. It does not send real emails, so the confirmation link is shown on the page. Add an email service before using it with real students.

## Tests
The tests run the real website with a database in memory, so they do not need SQL Server. From the main folder:
```bash
dotnet test
```
They check who can open each page, the login limit, wrong and repeated data, and the management pages. GitHub runs them on every push, and also starts the website with a new SQL Server database.

## Screenshots

![screencapture-localhost-7068-Identity-Account-Register-2025-06-07-21_21_01](https://github.com/user-attachments/assets/8205e219-69a8-444a-ac36-7b6362643559)

![screencapture-localhost-7068-Identity-Account-Login-2025-06-07-21_21_28](https://github.com/user-attachments/assets/a3a23061-aecf-4a0c-bf36-7bb361395f51)

![Screenshot 2025-06-07 212350](https://github.com/user-attachments/assets/8aecb30b-9a6d-4ba5-96b0-10d06f57d5a4)

![Screenshot 2025-06-07 212615](https://github.com/user-attachments/assets/f7e187b2-c437-4b14-8b5a-fa21d396f6b5)

![Screenshot 2025-06-07 213012](https://github.com/user-attachments/assets/6c9a47a7-446b-4024-a778-9dddaca90fe3)

![Screenshot 2025-06-07 212940](https://github.com/user-attachments/assets/0ad87609-1afe-47e9-9dcc-a6f59ff339e7)

![Screenshot 2025-06-07 213327](https://github.com/user-attachments/assets/97f6b95d-c509-4870-83a7-fa68d5d6a00a)

![Screenshot 2025-06-07 213358](https://github.com/user-attachments/assets/8887f0e5-e476-4977-8962-cd3ed6b0e399)

### Management pages
![Courses](docs/screenshots/courses.png)

![Enrollments](docs/screenshots/enrollments.png)

### Dark mode
![Student details in dark mode](docs/screenshots/student-dark.png)

### On a phone
<img src="docs/screenshots/phone.png" alt="Students page on a phone" width="300">

## License
[MIT](LICENSE)
