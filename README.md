# E-Commerce Order Management & Analytics System

A fully featured RESTful API built using **Django**, **Django REST Framework**, and **PostgreSQL**.  
This project supports user authentication, product & inventory management, orders, analytics, activity logs, and automated cron jobs.

---

## 🚀 Features

### 1. Authentication & User Management
- User registration, login, logout  
- JWT/Token-based authentication  
- User profile CRUD  
- User types: **customer**, **admin**  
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
Provides admin insights:
- Total orders, revenue  
- Today’s revenue & orders  
- Low-stock product count  
- Top-selling products  
- Sales trends  
- Order status distribution  
- Daily Sales aggregation model  

### 6. Cron Jobs
Using **Celery Beat / django-crontab / APScheduler**:
- Daily Sales Aggregation  
- Low Stock Alerts  
- Pending Order Reminder  

### 7. Advanced Feature Implemented
- CSV Order Export 


---

## 🏗 Project Structure

django-assessment/
├── config/
|
│── accounts/
│── products/
|── analytics/
|── activity_logs/
├── cron/
├── utils/
├── tests/
├── manage.py
├── requirements.txt
├── README.md
└── API_DOCUMENTATION.md



python -m venv venv
source venv/bin/activate
3️⃣ Install Requirements
bash
Copy code
pip install -r requirements.txt
4️⃣ Configure Environment File
Create .env based on .env.example:

ini
Copy code
SECRET_KEY=your-secret-key
DATABASE_NAME=ecom_db
DATABASE_USER=postgres
DATABASE_PASSWORD=yourpassword
DATABASE_HOST=localhost
DATABASE_PORT=5432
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