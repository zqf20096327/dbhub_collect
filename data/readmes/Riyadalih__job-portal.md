# Online Job Portal

Java web app (Servlets, JSP, JDBC) with a cloud MySQL-compatible database. No Eclipse IDE needed.

**Features:** applicant and company registration, login, vacancy posting, job search and apply, interview messages (shown in the applicant's account).

## Run

1. Install JDK 17+, Maven and Git.
2. Create a free **TiDB Cloud Starter** instance (MySQL-compatible). Click *Connect* and copy the host, user and password.
3. Set the variables (PowerShell):

       $env:DB_URL="jdbc:mysql://YOUR_HOST:4000/test?sslMode=VERIFY_IDENTITY"
       $env:DB_USER="YOUR_PREFIX.root"
       $env:DB_PASSWORD="YOUR_PASSWORD"

   On macOS/Linux use `export DB_URL="..."` and so on.
4. `mvn jetty:run`, then open http://localhost:8080

Tables are created automatically on first use.
