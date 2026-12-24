# Achievers Portal

A website and member portal for Achievers Club Nashik, built as a single Next.js application with server-side API routes and a MySQL-compatible database.

Live site: <https://www.acheiversclubofficial.in/>

## Overview / Key Capabilities

**Public**

- Home, about, events and contact pages.
- Contact form that emails the club and sends an auto-reply through Resend.
- Membership application with an emailed one-time code, an optional referrer and a PAN card declaration.
- Password reset with an emailed one-time code.

**Members and mentors**

- Dashboard to create, update and delete personal tasks.
- Profile picture upload (JPEG, PNG or WebP, up to 2 MB).
- Export of their own profile and tasks as CSV or JSON.
- Member directory with search by name or email, role filter and WhatsApp links.
- Achibot, a chat assistant that uses Llama 3.3 70B through Groq.
- Light and dark themes.

**Admin**

- Approve applicants as members or mentors, or reject them.
- Record referrers and view the referral tree.
- Assign tasks and view membership and task counts.

## Architecture and Design Decisions

### Layout

| Path | Contents |
| --- | --- |
| `src/app/` | Pages (App Router) |
| `src/app/api/` | Route handlers |
| `src/app/components/` | Chatbot, avatar upload and theme components |
| `src/lib/` | Database pool, JWT helpers, validators and utilities |
| `src/proxy.ts` | Role checks for `/admin`, `/dashboard` and `/directory` |
| `public/` | Static images |

### Data flow

1. Pages call the route handlers under `/api`.
2. Handlers query the database with parameterized SQL through a `mysql2` pool.
3. Login stores a signed JWT (HS256, 7 days) in an HTTP-only cookie.
4. Handlers and `src/proxy.ts` read the role from that token.
5. Email goes through Resend, and chat requests go to Groq. Both calls run on the server.

### Persistence

The database holds four tables: `Users`, `Applications`, `Tasks` and `OTPVerifications`. Browser `localStorage` holds only the theme choice.

### Trade-offs

- **One application:** pages and API deploy together.
- **Raw SQL, no ORM:** queries stay visible, but the repository has no migrations.
- **Role stored in the token:** no database lookup per check, but a role change applies only after the next login.
- **Profile pictures stored as base64 in `Users`:** no file storage service is needed, but rows and directory responses grow large.

`ARCHITECTURE.md` describes a design that differs from the current code. Treat the source as authoritative.

## Prerequisites

- Node.js 20.9.0 or later.
- npm (the repository includes `package-lock.json`). Main locked versions: Next.js 16.1.6, React 19.2.3, TypeScript 5.9.3.
- A MySQL-compatible database, such as TiDB Cloud.
- A Resend account with a verified sending domain.
- A Groq API key for the chatbot.
- Network access to Google Fonts during the build.

## Local Setup and Run Commands

1. Clone and install.

   ```sh
   git clone https://github.com/svjadhav2010-hub/achievers-portal.git
   cd achievers-portal
   npm ci
   ```

2. Create the tables. This schema is derived from the application's queries, not exported from the live database.

   ```sql
   CREATE TABLE Users (
     id            CHAR(36) PRIMARY KEY,
     fullName      VARCHAR(150) NOT NULL,
     email         VARCHAR(190) NOT NULL UNIQUE,
     password_hash VARCHAR(100) NOT NULL,
     role          VARCHAR(20) NOT NULL DEFAULT 'PENDING',
     referred_by   CHAR(36),
     phone         VARCHAR(20),
     avatar_url    MEDIUMTEXT,
     created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE Applications (
     id           CHAR(36) PRIMARY KEY,
     user_id      CHAR(36) NOT NULL,
     startup_name VARCHAR(190),
     has_pan_card BOOLEAN NOT NULL,
     status       VARCHAR(20) NOT NULL DEFAULT 'PENDING'
   );

   CREATE TABLE Tasks (
     id         CHAR(36) PRIMARY KEY,
     user_id    CHAR(36) NOT NULL,
     title      VARCHAR(255) NOT NULL,
     status     VARCHAR(20) NOT NULL DEFAULT 'pending',
     due_date   DATE,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );

   CREATE TABLE OTPVerifications (
     email      VARCHAR(190) NOT NULL,
     otp        VARCHAR(6) NOT NULL,
     expires_at DATETIME NOT NULL,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   ```

3. Create `.env.local` with the variables in [Configuration](#configuration).

4. Start the development server, then open <http://localhost:3000>.

   ```sh
   npm run dev
   ```

5. Register an account, then make it the first admin.

   ```sql
   UPDATE Users SET role = 'ADMIN' WHERE email = 'you@example.com';
   ```

6. Build and start for production.

   ```sh
   npm run build
   npm start
   ```

## Configuration

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `DATABASE_URL` | Yes | None | `mysql://<user>:<password>@<host>:<port>/<database>`; TiDB Cloud also needs TLS options |
| `JWT_SECRET` | Yes | Insecure development fallback in code | Signs session tokens; use a random value of 32 or more characters |
| `RESEND_API_KEY` | Yes | None | Sends one-time codes and contact emails |
| `GROQ_API_KEY` | For chat | None | Calls the Groq API |
| `CONTACT_TO_EMAIL` | No | `hello@achieversnashik.in` | Receives contact form messages |

The sender address, site URL and chatbot instructions are hard-coded in the source.

## Testing and Linting

| Check | Command |
| --- | --- |
| Lint | `npm run lint` |
| Type check | `npx tsc --noEmit` |

The repository has no unit tests. The type check passes. Lint currently reports errors.

## Known Limitations

- There are no automated tests or database migrations.
- The events page content is static.
- The directory and member lists have no pagination.
- Registration writes to two tables without a transaction.
- The chatbot keeps no history on the server and sends only the last 10 messages to the model.
- `Sitemap.ts`, `Robots.ts` and the `Layout.tsx` files are capitalized, so Next.js does not treat them as metadata or layout files on case-sensitive systems.
- The Google Search Console verification code in `src/app/layout.tsx` is not set.
- `ProfilePictureUpload` calls an API route that does not exist; the dashboard uses `AvatarUpload` instead.

## License

The repository has no license file, so no permission to reuse, modify or redistribute the code is granted here.
