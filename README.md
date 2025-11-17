# E-Commerce Order Management & Analytics System

A fully featured RESTful API built using **Django**, **Django REST Framework**, and **PostgreSQL**.  
This project supports user authentication, product & inventory management, orders, analytics, activity logs, and automated cron jobs.

---

## 🚀 Features

### 1. Authentication & User Management
- User registration, login, logout  
- JWT/Token-based authentication  
- User profile CRUD  
- User types: `customer`, `admin`  
- Permissions: `IsAuthenticated`, `IsAdminUser`  

### 2. Product & Inventory Management
- Product CRUD (admin only)  
- Public product listing & details  
- Search by name & category  
- Low stock API  
- Auto slug generation  
- Pagination & filtering  

### 3. Order Management
- Create orders  
- Stock validation  
- Auto order number format: `ORD-YYYYMMDD-XXX`  
- Order cancellation (if pending)  
- Admin order management  
- Order items & subtotal calculation  

### 4. Activity Logs
- Logs all major activities:
  - User login/logout/register  
  - Product CRUD  
  - Order creation, status updates, cancellation  
  - Stock updates  
- Admin log filtering  
- User-specific activity history  

### 5. Analytics Dashboard
- Total orders, revenue  
- Today’s revenue & orders  
- Low-stock product count  
- Top-selling products  
- Sales trends  
- Order status distribution  
- Daily Sales aggregation model  

### 6. Cron Jobs
- Daily Sales Aggregation  
- Low Stock Alerts  
- Pending Order Reminder  
- Implemented via Celery Beat / django-crontab / APScheduler  

### 7. Advanced Feature Implemented
- CSV Order Export  

---

## 🏗 Project Structure

django-assessment/
├── config/
|── authentication/
|── products/
|── orders/
│── analytics/
│── activity_logs/
├── cron/
├── utils/
├── tests/
├── manage.py
├── requirements.txt
├── README.md
└── API_DOCUMENTATION.md




---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate
2️⃣ Install Requirements
bash
Copy code
pip install -r requirements.txt
3️⃣ Configure Environment File
Create a .env file based on .env.example:

ini
Copy code
# Django Settings
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# PostgreSQL Database
DATABASE_NAME=ecom_db
DATABASE_USER=postgres
DATABASE_PASSWORD=yourpassword
DATABASE_HOST=localhost
DATABASE_PORT=5432

# JWT / Authentication
JWT_SECRET_KEY=your-jwt-secret
JWT_ALGORITHM=HS256

# Email (Console backend for testing)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
4️⃣ Update settings.py for PostgreSQL & .env
python
Copy code
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("SECRET_KEY")
DEBUG = os.getenv("DEBUG", "True") == "True"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "127.0.0.1").split(",")

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DATABASE_NAME'),
        'USER': os.getenv('DATABASE_USER'),
        'PASSWORD': os.getenv('DATABASE_PASSWORD'),
        'HOST': os.getenv('DATABASE_HOST', 'localhost'),
        'PORT': os.getenv('DATABASE_PORT', '5432'),
    }
}

# Email backend
EMAIL_BACKEND = os.getenv("EMAIL_BACKEND")
5️⃣ Apply Migrations
bash
Copy code
python manage.py makemigrations
python manage.py migrate
6️⃣ Create Superuser
bash
Copy code
python manage.py createsuperuser
7️⃣ Run Server
bash
Copy code
python manage.py runserver
