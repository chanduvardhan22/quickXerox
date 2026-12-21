# QuickXerox – QR-Based Online Xerox Management System

QuickXerox is a web-based Xerox ordering system that allows customers to upload documents and submit printing requests online by scanning a QR code. The shop admin can manage customer orders, view uploaded documents, check printing preferences, and update order statuses through the Django Admin dashboard.

## 🚀 Project Overview

The main goal of QuickXerox is to reduce waiting time at Xerox shops by allowing customers to submit their printing requirements online.

### How It Works

1. Customer scans the QR code displayed at the Xerox shop.
2. The customer opens the QuickXerox website.
3. Enters their name and mobile number.
4. Uploads a document.
5. Selects printing preferences.
6. Submits the order.
7. Shop admin views the order and manages its status.

## ✨ Features

### Customer Features
- Customer name and mobile number submission.
- Document upload (PDF, JPG, JPEG and PNG).
- Multiple copies selection.
- Black & White and Colour printing options.
- Single-side and Double-side printing options.
- Page range selection.
- Online order submission.

### Admin Features
- Django Admin dashboard.
- View customer details.
- View and download uploaded documents.
- View printing preferences.
- Manage customer orders.
- Filter orders by status and date.
- Search customers by name and mobile number.
- Update order status.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| SQLite | Database |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Django ORM | Database operations |
| Django FileField | Document upload and storage |

## 📂 Project Structure

```text
QuickXerox/
│
├── backend/
│   ├── config/
│   ├── customers/
│   ├── orders/
│   ├── media/
│   ├── manage.py
│   └── db.sqlite3
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd QuickXerox
```

### 2. Navigate to Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django django-cors-headers
```

### 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Admin Account

```bash
python manage.py createsuperuser
```

### 8. Start Django Server

```bash
python manage.py runserver
```

### 9. Open the Frontend

Open `frontend/index.html` using VS Code Live Server.

## 🔗 Application URLs

| Page | URL |
|---|---|
| Customer Website | `http://127.0.0.1:5500/` |
| Django API | `http://127.0.0.1:8000/api/` |
| Django Admin | `http://127.0.0.1:8000/admin/` |

## 🗄️ Database Models

The project uses three main models:

- **Customer:** Stores customer name, mobile number and registration date.
- **Order:** Stores customer order details, order date, total amount and order status.
- **UploadedFile:** Stores uploaded document references.
- **PrintDetails:** Stores copies, colour type, printing side and page range for each uploaded file.

## 🔮 Future Enhancements

- QR code generation for shop access.
- Customer order tracking page.
- Automatic printing cost calculation.
- Online payment integration.
- Admin dashboard with order statistics.
- Multiple Xerox shop support.
- Order notifications through SMS or WhatsApp.

## 👨‍💻 Developer

Developed as a Python and Django full-stack web development project.

**Project Name:** QuickXerox  
**Category:** Full-Stack Web Application  
**Backend:** Python & Django

---

*QuickXerox – Making Xerox Ordering Simple, Fast and Convenient.*
