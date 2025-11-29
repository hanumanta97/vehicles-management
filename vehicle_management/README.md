# Vehicle Management System

A Django web application for managing vehicle records with role-based permissions.

---

## About This Project

This is a vehicle management system I built as part of a technical assessment. The application lets you manage vehicle information with different access levels for different types of users. Super admins get full control, admins can edit and view, while regular users can only view the records.

I've focused on making it secure (XSS protection, IP filtering) and using proper object-oriented programming throughout the codebase.

**Developer:** Hanumanta Mannade  
**Submission Date:** November 30, 2025  
**Built for:** Konsultera Solutions Pvt. Ltd.

---

## What It Does

The main features:
- Add, edit, delete, and view vehicle records
- Three user roles with different permissions
- Search through vehicles in real-time
- Clean, responsive interface that works on mobile too
- Protection against common security issues

---

## Tech Stack

**Backend:**
- Django 4.2.7
- Python 3.8+
- SQLite database

**Frontend:**
- HTML5, CSS3, JavaScript
- No external frameworks - kept it simple

**Security:**
- bleach library for XSS protection
- Custom middleware for IP filtering

---

## Getting Started

### What You Need
- Python 3.8 or higher
- pip
- About 100 MB disk space

### Installation

1. **Extract the project**
```bash
unzip vehicle_management.zip
cd vehicle_management
```

2. **Set up virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up the database**
```bash
python manage.py migrate
```

5. **Create your admin account**
```bash
python manage.py createsuperuser
```
Follow the prompts to set username and password.

6. **Start the server**
```bash
python manage.py runserver
```

7. **Open in browser**
Go to: http://127.0.0.1:8000/

---

## Setting Up User Roles

After installation, you'll want to create test users:

1. Go to http://127.0.0.1:8000/admin/
2. Login with your superuser account
3. Click "Users" → "Add User"
4. Create users and assign roles:
   - **Super Admin** - Full access to everything
   - **Admin** - Can edit and view
   - **User** - View only

Then logout and test with different user accounts to see how permissions work.

---

## Project Structure

```
vehicle_management/
├── manage.py
├── requirements.txt
├── vehicle_management/      # Main settings
│   ├── settings.py
│   └── urls.py
└── vehicles/                 # Main app
    ├── models.py            # Database models
    ├── views.py             # Business logic
    ├── forms.py             # Form handling with XSS protection
    ├── middleware.py        # IP filtering
    ├── decorators.py        # Permission checks
    └── templates/
        └── vehicles/
            ├── index.html   # Main page
            └── login.html   # Login page
```

---

## User Permissions

Here's what each role can do:

| Action | Super Admin | Admin | User |
|--------|-------------|-------|------|
| Add vehicles | Yes | No | No |
| Edit vehicles | Yes | Yes | No |
| Delete vehicles | Yes | No | No |
| View vehicles | Yes | Yes | Yes |

---

## Security Features

### XSS Protection
All user input gets sanitized using the bleach library. Try entering `<script>alert('test')</script>` in any field - it'll be stripped out automatically.

The protection happens in two places:
- Backend: In the form validation (forms.py)
- Frontend: When displaying data (index.html)

### IP Filtering
There's a custom middleware that can restrict access based on IP addresses. It's disabled by default, but you can enable it in settings.py:

```python
IP_WHITELIST_ENABLED = True
ALLOWED_IPS = ['127.0.0.1', '::1', 'your-ip-here']
```

When enabled, only IPs in the whitelist can access the application.

---

## How I Used OOP

The codebase follows object-oriented principles:

**Encapsulation:** The CustomUser model has methods like `can_create()` and `can_edit()` that hide the internal role logic.

**Inheritance:** CustomUser extends Django's AbstractUser. Forms inherit from both ModelForm and a custom XSS protection mixin.

**Abstraction:** Role checking is abstracted into decorators, so views don't need to worry about the implementation details.

**Composition:** The VehicleForm combines XSS protection functionality with Django's form handling.

**Polymorphism:** The same method (like `can_create()`) returns different results based on the user's role.

---

## API Endpoints

The application uses these endpoints:

**Authentication:**
- `POST /api/login/` - Login
- `POST /api/logout/` - Logout

**Vehicles:**
- `GET /api/vehicles/` - List all vehicles
- `GET /api/vehicles/<id>/` - Get one vehicle
- `POST /api/vehicles/create/` - Add new vehicle (Super Admin only)
- `PUT /api/vehicles/<id>/update/` - Edit vehicle (Admin+)
- `DELETE /api/vehicles/<id>/delete/` - Delete vehicle (Super Admin only)

All responses are in JSON format.

---

## Testing

Here's how to test everything works:

**Basic CRUD:**
1. Login as Super Admin
2. Add a vehicle (should work)
3. Edit it (should work)
4. Delete it (should work)

**Permission Testing:**
1. Login as Admin → Should see edit buttons but not add/delete
2. Login as User → Should only see the list, no action buttons

**XSS Testing:**
Try entering `<script>alert('XSS')</script>` in the vehicle model field. It should save as plain text.

**Search:**
Type in the search box - results filter in real-time without page reload.

---

## Configuration Options

You can change these in `settings.py`:

```python
# Enable/disable IP filtering
IP_WHITELIST_ENABLED = False

# Add allowed IPs
ALLOWED_IPS = ['127.0.0.1', '::1']

# Debug mode (turn off in production)
DEBUG = True
```

---

## Common Issues

**"Port already in use"**
```bash
python manage.py runserver 8080
```

**"Permission denied" errors**
Check the user's role in the admin panel. Make sure it's set correctly.

**Login not working**
If you forgot your password, create a new superuser:
```bash
python manage.py createsuperuser
```

**Static files not loading**
```bash
python manage.py collectstatic
```

---

## What Could Be Added Later

Some ideas for future improvements:
- Upload vehicle photos
- Export data to Excel
- Email notifications
- More detailed search filters
- Vehicle maintenance tracking
- PostgreSQL for production use

---

## Files Included

- **README.md** (this file)
- **requirements.txt** - All Python packages needed
- **SETUP_INSTRUCTIONS.txt** - Quick start guide
- **db.sqlite3** - Database with sample data
- All source code files

---

## Notes

The application is ready to use right after setup. I've included some sample data so you can see how it works immediately.

The UI is intentionally simple but functional. I focused more on the backend logic, security features, and clean code structure since this is a backend developer position.

All the requirements from the test (CRUD, roles, OOP, XSS, IP filtering) are implemented and working.

---
