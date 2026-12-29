# AlumniConnect

College alumni aur students ko ek hi jagah connect karne wala portal. Students verified alumni se mentor dhoondh sakte hain, careers par guidance le sakte hain, aur events/jobs dekh sakte hain. Admin verification aur moderation sambhalta hai, faculty apne department ki activity dekh sakti hai.

**Stack:** React + Tailwind (5173) · Spring Boot + JWT + MySQL 8 (8081) · FastAPI (8000)

## Abhi kya kaam karta hai

- **Login aur roles:** registration, login, JWT token, aur 4 roles — `STUDENT`, `ALUMNI`, `FACULTY`, `ADMIN`. Har role ka apna dashboard aur sidebar hota hai. Forgot/reset password dev mode me token se chalta hai.
- **Profile aur verification:** student career profile aur alumni work profile. Naya alumni `PENDING` hota hai; admin approve karne ke baad `VERIFIED`. Public directory aur public profile par sirf verified alumni dikhte hain.
- **Alumni directory:** search + department, batch, location, company, industry, designation, skill filters aur pagination.
- **Admin analytics:** total counts aur department/batch/industry ke breakdown.
- **Mentor recommendations aur mentorship:** pehle rules (skills, career goal, industry, department) se suggestions, upar se local MiniLM embeddings se semantic score. Final score 60% semantic + 40% rules hota hai, aur reason bhi dikhaya jata hai. FastAPI band ho to automatically sirf rules se chal jata hai. Mentorship request bhejna, accept/reject karna, aur notifications sab kaam karte hain.
- **Career guide:** 8 curated career docs (resume, SDE prep, internships, roadmaps, mentorship etiquette) ko 35 chunks me baant kar local embeddings se relevant hissa nikalta hai aur source ke saath jawab deta hai. Default mode poori tarah offline hai (`local-rag`). Optional Gemini key set karne par LLM se jawab ban sakta hai (`llm-rag`), lekin key na ho to kuch break nahi hota. Knowledge base me alumni ki personal details nahi hoti; email/phone redaction aur off-topic/medical guardrails hain. Ye tool supplementary hai, human mentor ya faculty ki jagah nahi leta.
- **Embedding cache:** `ai_embedding_cache` table me 384-dim vectors `SHA-256(model + text)` key se save hote hain. Alumni verify hone, profile edit hone, ya admin cache clear karne par purane vectors apne aap invalidate ho jate hain.
- **Events aur jobs:** events banana + RSVP, aur jobs/internships listings. Alumni se aaye jobs/events/stories admin approve karne tak public nahi dikhte.
- **Faculty oversight:** `FacultyProfile`, department ke students, unke career goals aur mentorship requests dekhne ka page.
- **Email aur photo upload:** Brevo SMTP (`smtp-relay.brevo.com:587`, STARTTLS) se verification/mentorship/moderation emails; credentials na ho to console me `[DEV MODE]` log. Profile photo Cloudinary par (signed ya unsigned) upload hoti hai; credentials na ho to local `uploads/` fallback. Dono secret values gitignored `.env` me rehti hain.
- **Moderation, audit log aur success stories:** admin moderation queue (jobs/events/stories), `audit_logs` table me verification/moderation/consent actions, aur sirf approved + explicit consent + verified author wali success stories public par dikhti hain. Alumni consent kabhi bhi withdraw kar sakta hai.

### Abhi baaki hai (jhooth nahi bol rahe)
Cloud/AWS par deploy abhi nahi kiya — pehle locally poora verify kiya hai, cloud baad me karenge. AI confidence ko har request ke hisaab se calibrate karna abhi pending hai.

## Local setup (Windows)

### Docker se chalana (sabse aasan)
4 containers bante hain: `mysql:8.0` (sirf andar, host 3306 ko touch nahi karta), `ac-fastapi` (8000), `ac-backend` (8081), `ac-frontend` (nginx, 5173).

```powershell
# Pehle local non-Docker services band karo (ports 8000/8081/5173 khali karne ke liye):
.\start-local.ps1 -Stop

# Apne gitignored backend .env se root .env sync karo aur containers build/start karo:
.\docker-local.ps1

docker compose ps
docker compose logs -f backend
.\docker-local.ps1 -Stop     # volumes (mysql_data / ai_model_cache / uploads_data) safe rehte hain
```
Pehli build me base images pull hote hain aur FastAPI ~90 MB ka ONNX model `ai_model_cache` volume me download karta hai; uske baad offline chal jata hai. Volumes bhi hatane ho to `docker compose down -v`.

Docker par live check: 4/4 containers healthy, API smoke test 21/21, matching/guidance checks 19/19, moderation/email checks 13/13.

### Bina Docker ke (seedha Windows par)
1. MySQL 8 chala lo (`localhost:3306`, database `alumniconnect`).
2. `AlumniConnect-Backend/.env.example` → `AlumniConnect-Backend/.env` copy karke `DB_PASSWORD` set karo. `ai-service/.env.example` → `ai-service/.env` bhi copy karo (Gemini key optional; khali chhodne par offline mode chalta hai).
   Email aur Cloudinary bhi optional hain — keys `.env.example` me likhi hain. **`.env` files gitignored hain, kabhi commit ya share mat karna.**
3. Ek command me teeno services start karo:
   ```powershell
   .\start-local.ps1 -WithFrontend
   .\start-local.ps1 -Stop
   ```
   Ya alag-alag: `.\run-dev.bat` (backend), `npm --prefix AlumniConnect run dev` (frontend), `.\AlumniConnect-Backend\ai-service\.venv\Scripts\python.exe -m uvicorn app:app --app-dir AlumniConnect-Backend\ai-service --port 8000` (FastAPI).

**IntelliJ IDEA se:**
- `AlumniConnect-Backend` ko Maven project kholo, JDK 25 set karo (`pom.xml` me `<java.version>25</java.version>`).
- FastAPI ke liye Run Configuration → Python: module `uvicorn`, parameters `app:app --app-dir ai-service --port 8000`, working directory `AlumniConnect-Backend`, interpreter `ai-service\.venv\Scripts\python.exe`. `app.py` apna `.env` khud load karta hai.
- Spring Boot ke liye Run Configuration → Spring Boot: main class `com.alumniconnect.AlumniConnectApplication`, working directory `AlumniConnect-Backend`. IntelliJ `.env` auto-load nahi karta, isliye `DB_PASSWORD`, `JWT_SECRET`, `MAIL_*`, `CLOUDINARY_*` ko Environment variables me daalo (ya EnvFile plugin use karo).
- Start order: MySQL → FastAPI (8000) → Spring Boot (8081) → frontend (5173).

**PowerShell se alag-alag:**
```powershell
Get-Content AlumniConnect-Backend\.env | Where-Object { $_ -and !$_.StartsWith('#') -and $_.Contains('=') } | ForEach-Object {
    $k, $v = $_.Split('=', 2); [Environment]::SetEnvironmentVariable($k, $v.Trim())
}
& 'C:\Program Files\JetBrains\IntelliJ IDEA Community Edition 2025.1.1\plugins\maven\lib\maven3\bin\mvn.cmd' -f AlumniConnect-Backend\pom.xml spring-boot:run
```

### Demo accounts
Sabka password `Alumni@123`:

| Role | Email |
| --- | --- |
| Admin | `admin@alumniconnect.edu` |
| Student | `student@alumniconnect.edu` |
| Verified Alumni | `aarav.sharma@alumniconnect.edu` |
| Pending Alumni | `meera.nair@alumniconnect.edu` |
| Faculty (CSE) | `faculty@alumniconnect.edu` |

## Verify kaise karein
- `mvn -q -DskipTests compile` → PASS
- `node AlumniConnect-Backend/smoke-test.mjs` (services chalte hue) → 21/21
- `http://127.0.0.1:8000/health` → `loaded: true`, `knowledgeChunks: 35`, `llmEnabled: true/false`
- `http://localhost:8081/api/v1/mentorship/ai-status` → hybrid score aur `embeddingCacheRows`
- `npm --prefix AlumniConnect run build` aur `npm --prefix AlumniConnect run lint` → 0 errors

## GitHub par push
```powershell
git status --short
git add .
git status --short | Select-String '\.env$|xsmtpsib|AQ\.'   # empty hona chahiye
git commit -m "Describe the change"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
`node_modules/`, `.venv/`, `target/`, `dist/`, `uploads/`, `*.log`, `tmp-*.html` aur saare `.env` / `.env.*` (sirf `*.env.example` chhod kar) gitignored hain. Chat me share hua koi Gemini key ho to revoke kar dena.
