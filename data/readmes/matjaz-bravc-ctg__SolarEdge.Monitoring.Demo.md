![](res/Title.png)

At the end of last year, I had a solar system installed at home. And as a proud owner, I wanted to visualize the most important indicators of the system in a simple way.
For this purpose I've used **[SolarEdge API](https://www.solaredge.com/sites/default/files//se_monitoring_api.pdf)**, **[MySQL](https://www.mysql.com/)** as storage and **[Grafana](https://grafana.com/)** for vusualizing indicators. But let's go step-by-step.

# SolarEdge API Access

The SolarEdge API can be accessed via HTTPS protocol only. SolarEdge monitoring server supports both HTTPS/1.0 and HTTPS/1.1 protocols. All APIs are secured via an access token: **every access to the API requires a valid token** as a URL parameter named **api_key**. For example: **api_key= L4QLVQ1LOKCQX2193VSEICXW61NP6B1O**  
An API key can be generated to enable access to specific sites (via Site API key) or to all sites within a specific account (via Account API key).

![](res/solaredge-api-key.png)

# Running in Docker

## Docker-Compose Files
**docker-compose.yml** file with setup for all the containers looks like this:
```yml
services:
  solaredge.monitoring.demo:
    container_name: solaredge_openapi
    image: solaredgemonitoringdemo:latest
    restart: on-failure
    hostname: solaredge.monitoring.demo.openapi
    build:
      context: .
      dockerfile: src/SolarEdge.Monitoring.Demo/Dockerfile
    networks:
      - common_network
    depends_on:
      mysql:
        condition: service_healthy

  grafana:
    image: grafana/grafana-enterprise
    container_name: solaredge_grafana
    restart: unless-stopped
    volumes:
      - grafana_data:/var/lib/grafana
      - ./datasources:/etc/grafana/provisioning/datasources/
      - ./dashboards:/etc/grafana/provisioning/dashboards/
    labels:
      org.label-schema.group: "Monitoring"    
    networks:
      - common_network
    depends_on:
      mysql:
        condition: service_healthy

  mysql:
    image: mysql
    container_name: solaredge_mysql
    restart: always
    volumes:
      - mysql_data:/var/lib/mysql
      - ./scripts/initdata.sql:/docker-entrypoint-initdb.d/2.sql
    labels:
      org.label-schema.group: "Database"
    networks:
      - common_network
    healthcheck:
      # 127.0.0.1 (TCP), not localhost (socket): during its first start MySQL runs a temporary server on the socket only
      test: ["CMD", "mysqladmin" ,"ping", "-h", "127.0.0.1"]
      interval: 5s
      timeout: 20s
      retries: 20

volumes:
    mysql_data:
    grafana_data:

networks:
    common_network:
        driver: bridge
```
The settings are in the **docker-compose.override.yml** file:
```yml
services:
  solaredge.monitoring.demo:
    environment:
      - ASPNETCORE_ENVIRONMENT=Production
      # The image runs as a non-root user, so the app listens on 8080 (not 80)
      - ASPNETCORE_HTTP_PORTS=8080
      # Set SOLAREDGE_SITE_ID and SOLAREDGE_API_KEY in your shell (not in this file) before docker-compose up
      - ServiceConfig__SolarEdgeSiteId=${SOLAREDGE_SITE_ID:-MY_SITE_ID}
      - ServiceConfig__SolarEdgeApiKey=${SOLAREDGE_API_KEY:-MY_API_KEY}
      - ServiceConfig__MySqlConnectionString=server=mysql;user=solar;password=solar;port=3306;database=SolarEdge;
      - ServiceConfig__OverviewJobCronSchedule=0 0/10 8-18 ? * * *
      - ServiceConfig__EnergyDetailsJobCronSchedule=0 0/5 8-18 ? * * *
      # The container runs in UTC: schedules and "today" use the time zone of the site
      - ServiceConfig__TimeZone=${SOLAREDGE_TIME_ZONE:-Europe/Ljubljana}
    ports:
      - 9900:8080

  grafana:
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
      - GF_USERS_ALLOW_SIGN_UP=false
      - GF_PATHS_LOGS=/var/log/grafana/
      - GF_LOG_MODE=console file
      - GF_LOG_LEVEL=info
      - GF_AUTH_ANONYMOUS_ENABLED=true
      - GF_AUTH_ANONYMOUS_ORG_NAME=SolarEdge Monitoring Demo
      - GF_AUTH_ANONYMOUS_ORG_ROLE=Editor
      - GF_DASHBOARDS_DEFAULT_HOME_DASHBOARD_PATH=/etc/grafana/provisioning/dashboards/SolarEdgeMonitoring.json
    ports:
      - 3000:3000

  mysql:
    environment:
      - MYSQL_DATABASE=SolarEdge
      - MYSQL_USER=solar
      - MYSQL_PASSWORD=solar
      - MYSQL_ROOT_PASSWORD=solar
    ports:
      - 3306:3306
```
Your SolarEdge **Site Id** and **API key** are read from the environment variables `SOLAREDGE_SITE_ID` and `SOLAREDGE_API_KEY`, so they never have to be written into a file of the repository. Set them in the shell before starting the containers, for example in PowerShell:
```powershell
$env:SOLAREDGE_SITE_ID = "<your-site-id>"
$env:SOLAREDGE_API_KEY = "<your-api-key>"
```
The containers run in UTC, so the time zone of your site is set too (`SOLAREDGE_TIME_ZONE`, default `Europe/Ljubljana`): the job schedules and what "today" and "this week" mean follow it.

# Setup the Containers
To execute compose file, open Powershell, and navigate to the compose file in the root folder. Then execute the following command: **docker-compose up -d --build --remove-orphans** (with Podman: **podman compose up -d --build**). To check all running Containers use **docker ps**.

![](res/docker.png)

# Update Energy details/overview data
You can update your energy details/overview data for custom or predefined date ranges with help of **[SolarEdge monitoring OpenAPI service](http://localhost:9900/swagger/index.html)** which is available locally on **http://localhost:9900/swagger/index.html** address:
![](res/swagger.png)

## How the data is updated
- At startup the service creates the database (when it does not exist yet) and, while it has no data, loads the overview and this week's energy details. This runs in the background: the API starts even when SolarEdge cannot be reached.
- Quartz jobs update the overview and today's energy details on the schedules `ServiceConfig:OverviewJobCronSchedule` and `ServiceConfig:EnergyDetailsJobCronSchedule` (Quartz cron expressions, checked at startup).
- The update endpoints load a whole date range with one SolarEdge request per year of data, so even a yearly update stays well within the API limit of 300 requests per day and site. They return the number of updated days, and **502 Bad Gateway** when SolarEdge rejects the request (for example 401 for a wrong API key).
- Weeks start on Monday, and days follow the time zone of the site (`ServiceConfig:TimeZone`, an IANA id such as `Europe/Ljubljana`; empty means the time zone of the server).

# Monitoring dashboard

Your data is visualized with **[Grafana](http://localhost:3000)** which is available locally on **http://localhost:3000** address. Enter default user name (admin) and password (admin), skip changing password, and voila, your SolarEdge monitoring dashboard is here:
![](res/grafana-dashboard.png)

You can also change the time range and the graphs will be updated accordingly.
![](res/grafana-time-range.png)

Enjoy!

# Running locally
Start MySQL in a container (or use your own) and keep the API key out of `appsettings.json` with user secrets:
```bash
docker-compose up -d mysql
```
```bash
dotnet user-secrets set ServiceConfig:SolarEdgeSiteId <your-site-id> --project src/SolarEdge.Monitoring.Demo
```
```bash
dotnet user-secrets set ServiceConfig:SolarEdgeApiKey <your-api-key> --project src/SolarEdge.Monitoring.Demo
```
```bash
dotnet run --project src/SolarEdge.Monitoring.Demo
```
The service checks its settings at startup and stops with a clear message when the Site Id or API key is missing.

# Tests
```bash
dotnet test --solution SolarEdge.Monitoring.Demo.sln
```
The tests (xUnit v3) need no containers and no SolarEdge account: they use SQLite instead of MySQL, a stub instead of the SolarEdge API and a fixed clock. They cover the mapping of the API responses, the requests (one per year of data, weeks from Monday), storing and updating days, the API endpoints and their errors, and the settings check.

## Prerequisites
- [Visual Studio](https://visualstudio.microsoft.com/vs/) 2026 or greater (or any editor with the .NET SDK)
- [.NET SDK 10.0](https://dotnet.microsoft.com/download/dotnet/10.0)
- [Docker](https://www.docker.com/resources/what-container) or [Podman](https://podman.io/)

## Tags & Technologies
- [.NET 10](https://github.com/dotnet/core/blob/main/release-notes/10.0)
- [Docker](https://www.docker.com/resources/what-container)  
- [SolarEdge Monitoring Server API](https://www.solaredge.com/sites/default/files//se_monitoring_api.pdf)
- [MySQL](https://www.mysql.com/)
- [Grafana](https://grafana.com/)
- [Quartz.NET](https://www.quartz-scheduler.net/)

## Licence
Licenced under [MIT](http://opensource.org/licenses/mit-license.php).
Contact me on [LinkedIn](https://si.linkedin.com/in/matjazbravc).

SOLAREDGE is a trademark and brand of [SolarEdge](https://www.solaredge.com/) Technologies Ltd.
