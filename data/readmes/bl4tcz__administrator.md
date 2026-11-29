# Essential Administrator

**A full-stack admin panel starter in TypeScript: users, profiles, role-based permissions, scheduled push notifications and a customizable dashboard, ready to fork.**

Every internal tool needs the same base: login, password recovery, users, roles, "who can do what", a dashboard and a way to notify people. Essential Administrator ships that base, so you can start a new admin panel with your business logic instead of the plumbing.

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![React 18](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-000000?logo=express&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Sequelize](https://img.shields.io/badge/Sequelize-52B0E7?logo=sequelize&logoColor=white)
![Firebase Cloud Messaging](https://img.shields.io/badge/Firebase-Cloud%20Messaging-FFCA28?logo=firebase&logoColor=black)
![SASS](https://img.shields.io/badge/SASS-CC6699?logo=sass&logoColor=white)
![BeyondJS](https://img.shields.io/badge/BeyondJS-meta--framework-E36F4C)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

> **Status:** under active development. Expect changes between commits.

## Features

- **Authentication**: email and password login with JWT (JSON Web Token) access tokens stored per session, logout, "forgot password" email and token-based password recovery.
- **Users**: create, edit, delete and list users, with search, column filters, pagination and a column selector. New users get a welcome email.
- **Profiles (roles)**: group users into profiles and assign each profile the modules, actions and dashboard widgets it can access.
- **Role-based permissions**: every admin endpoint is guarded by a `checkToken` + `checkPermission('<module>.<action>')` middleware on the server; the client hides menu items and redirects routes the user cannot access.
- **Modules and actions**: manage the permission catalog itself from the UI, so new sections plug into the same permission system.
- **Notifications**: send instant or scheduled push notifications to specific users or whole profiles through Firebase Cloud Messaging. Scheduling supports recurrence rules (rrule) and is driven by a cron job (node-cron); the header shows a notification inbox with read/unread state and history.
- **Customizable dashboard**: drag-and-resize widget grid (react-grid-layout) saved per user. Included widgets: welcome, totals, registered users by month (Chart.js), online users and users by location.
- **Excel / CSV**: bulk import users and profiles from a spreadsheet, download import templates, and export lists as `.xlsx` or `.csv`.
- **Light and dark mode**, collapsible sidebar, and user profile page.
- **Internationalization**: English and Spanish texts out of the box.
- **Transactional emails** (welcome, forgot password, password recovered) via Nodemailer, branded with your company name and logo.

## Tech stack

| Layer    | Technology |
| -------- | ---------- |
| Client   | React 18, TypeScript, SASS, Chart.js, react-grid-layout, react-select, react-day-picker, react-toastify, framer-motion, IndexedDB (idb) |
| Server   | Node.js, Express, TypeScript, Sequelize (`sequelize-typescript`), jsonwebtoken, Nodemailer, node-cron, rrule, formidable, firebase-admin |
| Database | MySQL (schema dump in [`docs/db.sql`](docs/db.sql); the dialect is configurable through Sequelize) |
| Push     | Firebase Cloud Messaging (web push with a service worker) |
| Tooling  | [BeyondJS](https://beyondjs.com) meta-framework (modules, bundling, dev server with hot reload) |

## Project structure

```
administrator/
├── client/                     # @essential-js/admin  (React web app)
│   ├── modules/
│   │   ├── components/         # list-view, modal, dialog, spinner, collapsible...
│   │   ├── helpers/            # API helper (session/token handling), base providers
│   │   ├── hooks/              # permissions and texts hooks
│   │   ├── models/             # entities (item + collection) and their API providers
│   │   ├── routing/            # session- and permission-aware route pipeline
│   │   ├── views/              # auth, dashboard, users, profiles, modules, notifications
│   │   └── widgets/            # dashboard widgets
│   ├── template/               # global SCSS, light/dark palettes
│   └── firebase-messaging-sw-example.js
├── server/                     # @essential-js/admin-server  (Express API)
│   ├── modules/
│   │   ├── http/               # Express server (port 5001) and routes
│   │   ├── engines/            # business logic per domain (auth, users, profiles, ...)
│   │   ├── db/                 # Sequelize models (one file per table)
│   │   ├── emails/             # email templates
│   │   └── helpers/            # JWT + permission middlewares, CRUD/route helpers, Excel
│   ├── excel/templates/        # import templates for users and profiles
│   └── .env.example
├── docs/
│   ├── db.sql                  # MySQL schema + config seed (no users)
│   └── arquitecture/client.md  # client architecture notes
└── packages.json               # BeyondJS workspace (client + server)
```

More detail on the client architecture: [`docs/arquitecture/client.md`](docs/arquitecture/client.md).

## Getting started

### Prerequisites

- Node.js and npm
- Yarn (the client uses `yarn.lock`)
- MySQL 8
- A Firebase project (for push notifications) and an SMTP account (for emails)
- The BeyondJS CLI: `npm i -g beyond`

### 1. Clone and install

```bash
git clone https://github.com/bl4tcz/administrator.git
cd administrator

# client dependencies
cd client && yarn && cd ..

# server dependencies
cd server && npm i && cd ..
```

### 2. Create the database

Create a MySQL database and import the schema:

```bash
mysql -u <user> -p <database_name> < docs/db.sql
```

Then create your first admin user (the dump ships no users). Passwords are stored as MD5 hashes:

```sql
SET @id = UUID();
INSERT INTO users (id, active, email, names, last_names, password)
VALUES (@id, 1, 'admin@example.com', 'Admin', 'User', MD5('change-me'));
INSERT INTO users_profiles (user_id, profile_id)
VALUES (@id, '0502b4cd-aabb-11ee-a26d-543aacbde303'); -- "Admin" profile
```

Log in with `admin@example.com` / `change-me` and change the password.

### 3. Configure the server

Copy the example file and fill in your values:

```bash
cp server/.env.example server/.env
```

| Variable | Purpose |
| -------- | ------- |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASS`, `DB_NAME` | Database connection |
| `DB_DIALECT` | Sequelize dialect, e.g. `mysql` |
| `DB_TIMEZONE` | Database timezone |
| `JWT_SECRET`, `JWT_EXPIRE_TIME` | Signing secret and lifetime of access tokens |
| `NOTIFICATIONS_CRON_TIMEZONE`, `NOTIFICATIONS_CRON_TIME_START_PATTERN` | Timezone and cron pattern for the scheduled-notifications job |
| `USER_DEFAULT_PASSWORD` | Initial password for users created from the panel |
| `FIREBASE_*` | Values from your Firebase service account JSON (Project settings > Service accounts > Generate new private key) |
| `MAILER_HOST`, `MAILER_PORT`, `MAILER_PASS`, `MAILER_FROM` | SMTP settings for Nodemailer |
| `COMPANY_NAME`, `COMPANY_LOGO` | Branding used in emails |
| `RECOVER_PASSWORD_LINK` | Base URL of the client recovery page, e.g. `localhost:6550/auth/recover?token=` |

### 4. Configure the client (Firebase web app)

In the Firebase console, add a **Web app** to your project and copy its config (`apiKey`, `authDomain`, `projectId`, `storageBucket`, `messagingSenderId`, `appId`, `measurementId`) into two files:

1. `client/firebase-messaging-sw.js`, based on [`client/firebase-messaging-sw-example.js`](client/firebase-messaging-sw-example.js) (the push service worker).
2. `client/modules/serverless-provider-setup/serverless-provider-setup/firebase-credentials.ts`, based on `firebase-credentials-example.ts` in the same folder.

The client talks to the API at `http://localhost:5001/admin/` (the `params.server` value in `client/package.json`).

### 5. Run

```bash
beyond run
```

Open the BeyondJS dashboard, go to **admin-server > Distributions** and press play on the `node` distribution to start the API (it listens on port 5001):

![Starting admin-server from the BeyondJS dashboard](readme/image.png)

Then open the client at **http://localhost:6550/**.

## Customizing

1. Fork the repository.
2. Add your own modules and actions from the **Modules** screen, then grant them to profiles.
3. Protect new endpoints with `checkToken` and `checkPermission('<module>.<action>')`.
4. Add views under `client/modules/views` and dashboard widgets under `client/modules/widgets`.

## Contributing

Contributions are welcome. Open an issue to report a bug or propose an idea, or send a pull request:

1. Fork the repo and create a branch: `git checkout -b feat/my-feature`
2. Commit your changes with a clear message.
3. Open a pull request describing what changed and why.

## License

Released under the [MIT License](LICENSE).

## Author

Built by **Bryant Caballero**, Senior Full Stack Developer. Portfolio: [dev.criollolabs.com](https://dev.criollolabs.com)

---

If this saves you time, consider starring the repo. It helps other developers find it.
