# EasySeva – Government Document Guide
Not a government website. Seed data is **to be verified**.

live website:https://easyseva-bihar.vercel.app/

## Local setup (Node 20.6+)
1. `npm install`
2. Create a free TiDB Cloud Starter cluster and open **Connect**.
3. Copy `.env.example` to `.env` and fill `DATABASE_URL`.
4. `npm run db:setup` creates the database, tables and seed data.
5. `npm run admin:create`
6. `npm run dev`

Deployment steps are added in stage 6.
