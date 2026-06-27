# Digital Dreams and Digital Studio

A premium, responsive Photo Studio Management Website built using Python Flask, SQLite, Bootstrap 5, and custom CSS styling (Dark Glassmorphism). It helps small studios manage appointments, track services, and interact with customers.

## Main Features

### Customer Side
- **Landing Page**: Visually striking hero area and services highlights.
- **About Us**: Information about our stories, photography philosophy, and gear details.
- **Services**: Photography packages priced in Indian Rupees (₹) with clear pricing guidelines.
- **Gallery**: Responsive portfolio grid showing professional captures.
- **Contact Us**: Get in touch via an interactive email query form.
- **Appointment Booking & Slot Check**: Dynamically loads slots based on date selection and locks already-booked slots (double-booking prevention).
- **Customer Dashboard**: Overview of current and past appointments with clear color-coded statuses.

### Admin Side
- **Admin Login**: Secure administration portal.
- **Dashboard Overview**: Metrics displaying total customers, booking counts, active sessions, and total revenue.
- **Service CRUD**: Add, edit, or delete studio photo packages.
- **Booking Status Manager**: Review, approve, reject, or mark completed sessions.
- **Contact Messages**: Read query messages sent by website visitors.
- **Gallery Uploads**: Upload new image files and titles straight into the live portfolio.

---

## Tech Stack
- **Backend**: Python Flask
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Bootstrap 5, Javascript (Vanilla)

---

## Folder Structure
```
photo_studio_system/
├── app.py
├── requirements.txt
├── database.db
├── schema.sql
├── README.md
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│       ├── portrait.jpg
│       ├── wedding.jpg
│       ├── product.jpg
│       └── family.jpg
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── services.html
│   ├── gallery.html
│   ├── contact.html
│   ├── login.html
│   ├── register.html
│   ├── booking.html
│   ├── admin/
│   │   ├── dashboard.html
│   │   ├── bookings.html
│   │   ├── customers.html
│   │   └── services.html
│   └── customer/
│       ├── dashboard.html
│       └── booking_status.html
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── booking.py
│   ├── service.py
│   └── contact.py
│
├── routes/
│   ├── auth.py
│   ├── booking.py
│   ├── admin.py
│   └── main.py
│
└── uploads/
```

---

## Local Setup & Run Instructions

### 1. Pre-requisites
Ensure Python 3.11+ is installed.

### 2. Install Dependencies
Run the following in the project root `photo_studio_system/` directory:
```bash
pip install -r requirements.txt
```

### 3. Run the Server
Launch the application:
```bash
python app.py
```
The server will start at `http://127.0.0.1:5000/`.

### 4. Credentials
- **Admin User**:
  - Email: `admin@digitaldreams.com`
  - Password: `admin123`
- **Customer Registration**:
  - Simply click **Register** on the website navigation bar to create a customer account.
