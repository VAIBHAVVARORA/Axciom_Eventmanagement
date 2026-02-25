# EventHub — Flask Event Management System

A full-stack Flask web application with User, Vendor, and Admin portals.

---

## 🚀 Setup & Run

### 1. Activate the Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```
> Your terminal prompt will show `(.venv)` when active.

### 2. Seed the Database (first time only)
```powershell
python seed.py
```

### 3. Run the App
```powershell
python app.py
```

### 4. Open in Browser
```
http://127.0.0.1:5000/auth/user/login
```

---

## 🔑 Login Credentials

| Role | Email | Password |
|------|-------|----------|
| **Admin** | `admin@eventhub.com` | `admin123` |
| **Vendor 1** | `rahul@vendor.com` | `vendor123` |
| **Vendor 2** | `priya@vendor.com` | `vendor123` |
| **User** | `user@eventhub.com` | `user123` |

> **Admin Signup Secret Code:** `ADMIN2026`

---

## 🔗 Key URLs

| Page | URL |
|------|-----|
| User Login | `/auth/user/login` |
| User Signup | `/auth/user/signup` |
| Vendor Login | `/auth/vendor/login` |
| Admin Login | `/auth/admin/login` |
| Admin Signup | `/auth/admin/signup` |
| User Portal | `/user/portal` |
| Products | `/user/products` |
| Cart | `/user/cart` |
| Admin Dashboard | `/admin/dashboard` |
| Vendor Dashboard | `/vendor/dashboard` |

---

## 📁 Project Structure

```
Axciom/
├── app.py              # Flask app factory
├── extensions.py       # SQLAlchemy + LoginManager
├── models.py           # Database models
├── seed.py             # Demo data seeder
├── requirements.txt    # Python dependencies
├── auth/               # Login/Signup routes
├── user/               # User portal routes
├── vendor/             # Vendor routes
├── admin/              # Admin routes
├── templates/          # HTML templates (19 pages)
└── static/             # CSS + JS assets
```

---

## 📦 Dependencies

- Flask >= 3.0
- Flask-SQLAlchemy >= 3.1
- Flask-Login >= 0.6
- Werkzeug >= 3.0

Install with:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## 🗄️ Database

- Uses **SQLite** (`instance/eventmgmt.db`) — no setup required.
- To **reset** the database, re-run `python seed.py`.
