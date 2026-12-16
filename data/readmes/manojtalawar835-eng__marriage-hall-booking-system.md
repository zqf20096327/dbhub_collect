# 💍 Marriage Hall Booking Management System

A web-based Marriage Hall Booking Management System developed using **Java, Spring Boot, Spring Data JPA, MySQL, HTML, CSS, JavaScript, and Bootstrap**.

The application helps manage marriage hall bookings, customer details, booking updates, cancellations, and reports through a user-friendly web interface.

---

## 📸 Project Screenshots

### 1. Home Page
![Home Page](home.png)

### 2. Booking Management Dashboard
![Booking Dashboard](dashboard%20.png)

### 3. Booking Reports
![Booking Reports](booking%20by%20report.png)

---
## Postman API Testing

The Marriage Hall Booking Management System provides REST APIs for managing marriage hall bookings.

### Live Application


Live Application URL

https://marriage-hall-booking-system-production.up.railway.app

API Documentation

API Base URL

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings

API Endpoints

1. GET - Retrieve All Bookings

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings

2. GET - Retrieve Booking by ID

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings/{id}

3. POST - Create a New Booking

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings

4. PUT - Update an Existing Booking

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings/{id}

5. DELETE - Delete a Booking

https://marriage-hall-booking-system-production.up.railway.app/api/v1/hall-bookings/{id}

6. GET - Retrieve Available Marriage Halls

https://marriage-hall-booking-system-production.up.railway.app/halls

Note: Confirm the hall-list route against your deployed controller mapping before publishing it.

**Base URL:**
```text
https://marriage-hall-booking-system-production.up.railway.app
```

### API Endpoints

The known booking API base path is:

```text
/api/v1/hall-bookings
```

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/hall-bookings` | Retrieve all bookings |
| GET | `/api/v1/hall-bookings/{id}` | Retrieve a booking by ID |
| POST | `/api/v1/hall-bookings` | Create a new booking |
| PUT | `/api/v1/hall-bookings/{id}` | Update an existing booking |
| DELETE | `/api/v1/hall-bookings/{id}` | Delete a booking |

**Note:** Confirm the individual controller mappings before using these routes. The exact cancellation endpoint and hall-list endpoint should also be documented from their controller mappings.

### Testing with Postman

1. Install and open [Postman](https://www.postman.com/downloads/).
2. Create a new HTTP request.
3. Enter the live application URL and API endpoint.
4. Select the appropriate HTTP method.
5. For POST and PUT requests, select **Body → raw → JSON**.
6. Send the request and inspect the response.

### Sample Booking JSON

```json
{
  "customerName": "Test Customer",
  "hallName": "Sree Lakshmi Kalyana Mantapa",
  "eventDate": "2026-12-25",
  "hallCapacity": 120,
  "rentAmount": 25000,
  "bookingStatus": "CONFIRMED"
}
```

Use this payload only if it matches the request DTO or entity fields accepted by your API.

### Technologies Used

- Java 17
- Spring Boot 3.4.2
- Spring Data JPA
- Hibernate
- MySQL-compatible TiDB Cloud
- Maven
- Render Cloud Hosting
- Postman for API testing

### Live Project

[Open Marriage Hall Booking Management System](https://marriage-hall-booking-system-sm.onrender.com)
## ✨ Features

- Add new marriage hall bookings.
- View all customer bookings.
- Edit existing booking details.
- Cancel bookings with confirmation.
- Permanently delete bookings with confirmation.
- Five predefined marriage halls.
- Automatic hall rent and capacity selection.
- Event date must be in the future.
- Prevent duplicate bookings for the same hall and date.
- Cancelled bookings do not block new bookings.
- Generate booking reports.
- Filter reports by date range, minimum capacity, and booking status.
- REST API for booking management.
- Responsive and user-friendly interface.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Java 17 | Backend programming |
| Spring Boot | Application framework |
| Spring Data JPA | Database operations |
| Hibernate | ORM |
| MySQL 8.x | Database |
| HTML5 | Web page structure |
| CSS3 | Styling |
| JavaScript | Frontend functionality |
| Bootstrap 5 | Responsive UI |
| Maven | Dependency management |
| Eclipse IDE | Development environment |
| TiDB Cloud | Cloud database compatibility |

---

## 🏛️ Sample Marriage Halls

The application includes five predefined marriage halls.

| Marriage Hall Name | Capacity | Rent |
|---|---:|---:|
| Royal Palace Convention Hall | 500 | ₹85,000 |
| Grand Lotus Wedding Hall | 350 | ₹65,000 |
| Maharaja Banquet Hall | 250 | ₹50,000 |
| Green Garden Function Hall | 180 | ₹35,000 |
| Sree Lakshmi Kalyana Mantapa | 120 | ₹25,000 |

**Note:** These are demonstration values. Hall rent and capacity are automatically assigned by the backend based on the selected hall.

---

## 📋 Requirements

1. JDK 17 or later.
2. Eclipse IDE for Enterprise Java and Web Developers or Eclipse with Spring Tools.
3. MySQL Server 8.x.
4. Internet connection for Maven dependencies and Bootstrap CDN.

---

## 🚀 Installation and Setup

### Step 1: Download the Project

Download or clone this repository:

```bash
git clone https://github.com/manojtalawar835-eng/marriage-hall-booking-system.git
```

### Step 2: Import into Eclipse

1. Open Eclipse IDE.
2. Select **File → Import**.
3. Select **Maven → Existing Maven Projects**.
4. Browse to the extracted project folder.
5. Select `pom.xml`.
6. Click **Finish**.
7. Wait for Maven dependencies to download.

### Step 3: Configure MySQL

Open:

`src/main/resources/application.properties`

Update your database credentials:

```properties
spring.datasource.username=root
spring.datasource.password=YOUR_MYSQL_PASSWORD
```

Replace `YOUR_MYSQL_PASSWORD` with your actual MySQL password.

### Step 4: Start MySQL

Make sure your MySQL Server is running.

The application uses the database:

```sql
marriage_hall_db
```

The JDBC configuration creates the database if it does not exist.

Hibernate manages the table schema using:

```properties
spring.jpa.hibernate.ddl-auto=update
```

A matching manual database schema is also included in:

`src/main/resources/schema.sql`

### Step 5: Run the Application

1. Open the main Java application file:

   `MarriageHallBookingApplication.java`

2. Right-click the file.
3. Select **Run As → Java Application** or **Spring Boot App**.

### Step 6: Open in Browser

After successful startup, open:

http://localhost:8080

---

## 🌐 Application Pages

| Page | URL | Description |
|---|---|---|
| Home Page | http://localhost:8080/ | Home page with VIVAHA logo and wedding hall illustration |
| Booking Dashboard | http://localhost:8080/booking.html | Booking management dashboard |

---

## 🔗 REST API

The booking management REST API is available under:

```text
/api/v1/hall-bookings
```

It supports booking management operations such as adding, viewing, updating, cancelling, and deleting bookings.

---

## 🗄️ Database Information

- Database Name: `marriage_hall_db`
- Database: MySQL / TiDB Cloud
- ORM: Hibernate
- Persistence: Spring Data JPA
- Schema Management: Hibernate `ddl-auto=update`
- Manual Schema: `src/main/resources/schema.sql`

---

## ⚙️ Important Business Rules

1. Hall rent and capacity are assigned automatically by the backend.
2. Customers cannot enter arbitrary hall rent or capacity values.
3. Event dates must be in the future.
4. The same hall cannot be booked twice on the same date unless the previous booking is cancelled.
5. Cancelling a booking changes its status to `CANCELLED`.
6. Deleting a booking permanently removes its record after confirmation.
7. Hall names, rent, and capacity can be modified in `MarriageHallServiceImpl.java`.

---

## 🔐 Project Limitations

- This is a mini-project demonstration.
- Authentication and user login are not included.
- Real payment gateway integration is not included.
- Sample hall names, capacities, and rents are demonstration values.

---

## 👨‍💻 Developer

**Manoj Talawar**

GitHub: [@manojtalawar835-eng](https://github.com/manojtalawar835-eng)

Project Repository: [Marriage Hall Booking Management System](https://github.com/manojtalawar835-eng/marriage-hall-booking-system)

---

## 📄 License

This project is developed for educational and academic purposes.
