# Student-Clubs-Management-System
- This project is designed to help manage club activities, events, and members.
- Built with JavaScript and PHP, it allows administrators to create and manage events, while members can register and stay updated. The site features member profiles. The admin dashboard provides tools for managing clubs, events and members.

## 👥 Team

Mohamed Ahmed, Ahmed Abdelwahab, Omar Fergany and Abdullah Badawy.

## 🎯 Features

# 👤 For Club Members:
- Register and log in to their accounts
- Join clubs and view membership roles
- View upcoming events and register for them
- Maintain personal member profiles

# 🛠️ For Administrators:
- Add, edit, or remove clubs and members
- Create and manage events
- Assign and update member roles (e.g., President, Secretary)
- Search clubs and filter member lists

## 🎬 Demo video



https://github.com/user-attachments/assets/866dc7dd-2526-45a6-9bf3-df1f6a948276


[Watch the demo](docs/demo.mp4) (computer voice and captions).

## ▶️ Run the project

You need PHP 8.1 or newer and MySQL or MariaDB. [XAMPP](https://www.apachefriends.org/) has both.

1. Copy the project folder into `htdocs` and start Apache and MySQL.
2. Open phpMyAdmin, choose **Import**, and select `database.sql`. It creates the tables in a database called `test`, with sample clubs, events and students.
3. Open `http://localhost/Student-Clubs-Management-System/` and register an account.
4. To make your account the first admin, run this in phpMyAdmin with your own email:

   ```sql
   UPDATE test.register SET role = 'admin' WHERE email = 'you@example.com';
   ```

The database settings are the XAMPP defaults. To use another server, set `DB_HOST`, `DB_USER`, `DB_PASS` and `DB_NAME`.

## 🧩 How it works

```mermaid
flowchart LR
    U[Student or admin] --> P[PHP pages]
    P --> A[auth.php: login, roles, form tokens]
    A --> C[connect.php]
    C --> D[(MySQL)]
```

## ✅ Tests

With the site running, this checks access, forms, events and login through real requests:

```bash
php tests/run.php http://localhost/Student-Clubs-Management-System
```

GitHub Actions runs the same checks on every push.

![screencapture-localhost-Student-Clubs-Student-Clubs-index-php-2025-06-08-00_15_08](https://github.com/user-attachments/assets/ce4c282f-a6cd-41e3-9e6c-12ebc2b7f42b)

![Screenshot 2025-06-08 000034](https://github.com/user-attachments/assets/bf873f17-4012-4f18-9f8b-09ad23009fd5)

![Screenshot 2025-06-08 000047](https://github.com/user-attachments/assets/ab4f05cb-0944-4241-8dfe-342e0faa2d63)

![1737541542942](https://github.com/user-attachments/assets/02c2ffb1-9274-4b40-a202-a3ae2cd3903e)

![1737541506441](https://github.com/user-attachments/assets/650d4d45-2d0a-4795-b2bc-c74ed0dc2076)

![1737541598475](https://github.com/user-attachments/assets/dea33e80-4bfa-494f-9591-3ebd9f7c8b1b)

## 📄 License

[MIT](LICENSE)
