# Vehicle Service Management System

A web-based Vehicle Service Management System built with **Java/JSP**, **HTML/CSS**, and **MySQL** (deployed on **Apache Tomcat**, **Render**, and **TiDB Cloud**).

## Live Demo

- **Web App:** https://vehicleservice-managment-system.onrender.com/customer_login.jsp

## Features

- **Customer Authentication:** Registration and login (`customer_login.jsp`, `customer_register.jsp`, `customer_logout.jsp`)
- **Vehicle Management:** Add and manage customer vehicles (`add_vehicle.jsp`)
- **Service Booking:** Book vehicle services and view service records (`booking.html`, `insert.jsp`, `view.jsp`, `update.jsp`, `delete.jsp`)
- **Admin/Staff Login:** Separate login flow (`login.jsp`, `logout.jsp`)
- **API Endpoints:** `api_insert.jsp`, `api_list.jsp`, `api_me.jsp`

## Tech Stack

- **Backend:** JavaServer Pages (JSP), Apache Tomcat 9
- **Frontend:** HTML, CSS (`style.css`, `auth.css`)
- **Database:** MySQL / TiDB Cloud (`mysql-connector-j`)
- **Deployment:** Docker, Render

## Database Setup

Create the `vehicleservice` database and required tables (`customer`, `vehicle`, `service`) in MySQL or TiDB Cloud:

```sql
CREATE DATABASE IF NOT EXISTS vehicleservice;
USE vehicleservice;

CREATE TABLE IF NOT EXISTS customer (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    mobile CHAR(10) UNIQUE NOT NULL,
    password CHAR(64) NOT NULL
);

CREATE TABLE IF NOT EXISTS vehicle (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    vehicle_no VARCHAR(20) NOT NULL,
    vehicle_type VARCHAR(20) NOT NULL,
    model VARCHAR(50),
    FOREIGN KEY (customer_id) REFERENCES customer(id)
);

CREATE TABLE IF NOT EXISTS service (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_name VARCHAR(50),
    vehicle_no VARCHAR(20),
    vehicle_type VARCHAR(20),
    service_type VARCHAR(50),
    service_date DATE,
    cost DOUBLE,
    customer_id INT NULL
);
```

## Environment Variables

`dbconnect.jsp` reads the following environment variables (with `localhost:3306` as a local fallback):

- `DB_URL` — JDBC connection string (e.g., `jdbc:mysql://<host>:4000/vehicleservice?sslMode=REQUIRED&serverTimezone=UTC`)
- `DB_USER` — Database username
- `DB_PASS` — Database password

## Deployment (Render)

1. Push this repository to GitHub (including `Dockerfile`).
2. Create a new **Web Service** on [Render](https://render.com) with **Runtime: Docker**.
3. Add `DB_URL`, `DB_USER`, and `DB_PASS` under **Environment Variables**.
4. Deploy.
