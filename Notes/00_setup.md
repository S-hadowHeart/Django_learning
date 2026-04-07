# Django Setup & Installation - Complete Guide

## What is Django?

- **Django** = Web framework for building web applications with Python
- Includes: Database, admin panel, security, templating, URL routing
- **Advantage**: Write less code, do more (batteries included)
- **Use cases**: Websites, APIs, real-time applications, content management

---

## Prerequisites

Before installing Django, ensure you have:
- **Python** 3.8+ installed
- **pip** (Python package manager) - comes with Python
- **Terminal/PowerShell** access
- **Text editor or IDE** (VS Code recommended)

### Check Python Version
```bash
python --version
```

Should show: `Python 3.x.x` or higher

---

## Step 1: Create Virtual Environment

### What is Virtual Environment?

- **Virtual Environment** = Isolated Python workspace
- Each project has its own packages
- Prevents package conflicts
- **Best practice**: Always use venv for projects

### Method 1: Using Python's venv (Built-in)

```bash
# Create virtual environment (Windows)
python -m venv .venv

# Create virtual environment (macOS/Linux)
python3 -m venv .venv
```

### Method 2: Using uv (Faster Alternative)

**uv** = Ultra-fast Python package manager (recommended)

#### Install uv
```bash
pip install uv
```

#### Create Environment with uv
```bash
uv venv .venv
```

**Why uv?** 
- ⚡ 10-100x faster than pip
- ✅ Better dependency resolution
- 🔒 Secure by default
- 📦 Handles Python version management

---

## Step 2: Activate Virtual Environment

### Windows (PowerShell)
```bash
.venv\Scripts\Activate.ps1
```

### Windows (Command Prompt)
```bash
.venv\Scripts\activate.bat
```

### macOS/Linux
```bash
source .venv/bin/activate
```

### Success Indicator
After activation, terminal shows: `(.venv) your-prompt>`

---

## Step 3: Deactivate Virtual Environment

When done with project:
```bash
deactivate
```

Terminal prompt returns to normal (no `.venv`)

---

## Step 4: Install Django

### Using pip
```bash
pip install Django
```

### Using uv (Recommended)
```bash
uv pip install Django
```

### Verify Installation
```bash
django-admin --version
```

Should show: `Django 5.x` or latest version

---

## Step 5: Install Common Packages

These are useful for most projects:

```bash
# Database imaging (for file uploads)
uv pip install Pillow

# Environment variables
uv pip install python-dotenv

# Testing
uv pip install pytest pytest-django

# API development (optional)
uv pip install djangorestframework

# Admin theme (optional, makes admin prettier)
uv pip install django-admin-interface
```

---

## Creating Django Project

### Create Project
```bash
django-admin startproject superLearning
```

This creates folder: `superLearning/`

### Project Structure
```
superLearning/              # Project folder
├── superLearning/          # Project settings folder
│   ├── __init__.py        
│   ├── settings.py        # Configuration
│   ├── urls.py            # Main URL routing
│   ├── asgi.py            # For production
│   └── wsgi.py            # For production
├── manage.py              # Command runner
└── db.sqlite3             # Database (auto-created)
```

---

## Step 6: Create First App

Django organizes code into apps:

```bash
cd superLearning

# Create app
python manage.py startapp ironman
```

Creates folder: `ironman/` (your first app)

### App Structure
```
ironman/
├── migrations/            # Database changes
├── __init__.py
├── admin.py              # Admin panel setup
├── apps.py               # App configuration
├── models.py             # Database models
├── tests.py              # Tests
├── urls.py               # App URL routing
├── views.py              # Views (functions/classes)
└── templates/            # HTML files
```

---

## Step 7: Register App in Settings

Must tell Django about new app:

```python
# superLearning/settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'ironman',  # ← Add this line
]
```

---

## Step 8: Run Development Server

```bash
python manage.py runserver
```

**Output:**
```
Starting development server at http://127.0.0.1:8000/
```

### Access
- Website: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin/

---

## Step 9: Initial Database Setup

Django comes with default databases setup:

```bash
# Create migrations (record changes)
python manage.py makemigrations

# Apply to database
python manage.py migrate
```

Creates `db.sqlite3` file automatically

---

## Step 10: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

**Enter:**
- Username: (your choice, e.g., "admin")
- Email: (your email)
- Password: (strong password)
- Confirm Password: (repeat)

---

## Managing manage.py

### Common Commands

| Command | Purpose |
|---------|---------|
| `python manage.py runserver` | Start development server |
| `python manage.py startapp appname` | Create new app |
| `python manage.py makemigrations` | Create database changes |
| `python manage.py migrate` | Apply database changes |
| `python manage.py createsuperuser` | Create admin user |
| `python manage.py shell` | Python shell with Django |
| `python manage.py collectstatic` | Collect static files (production) |
| `python manage.py flush` | Delete all data from database |

---

## Virtual Environment Best Practices

### DO ✅
- Create venv for each project
- Activate before installing packages
- Use `requirements.txt` for dependencies
- Commit requirements.txt to git (not .venv)

### DON'T ❌
- Install packages without venv
- Use system Python for projects
- Commit .venv folder to git
- Use same venv for multiple projects

---

## requirements.txt

### Create Requirements File
```bash
pip freeze > requirements.txt
```

### Share Requirements
```bash
# Your requirements.txt
Django==4.2.0
Pillow==10.0.0
python-dotenv==1.0.0
```

### Install from Requirements
```bash
pip install -r requirements.txt
```

---

## Troubleshooting

### Command not found: python
**Solution**: Python not installed or not in PATH
- Install Python from python.org
- On macOS/Linux use `python3` instead

### Command not found: django-admin
**Solution**: Django not installed
```bash
uv pip install Django
```

### Port 8000 already in use
**Solution**: Use different port
```bash
python manage.py runserver 8001
```

### ModuleNotFoundError: No module named 'django'
**Solution**: 
- Check if venv is activated (`(.venv)` in terminal?)
- Install Django: `pip install Django`

### Cannot activate venv
**Solution**: Check .venv folder exists in current directory

---

## Quick Setup Script

Save this as `setup.bat` (Windows):
```batch
python -m venv .venv
.venv\Scripts\activate.bat
pip install Django Pillow python-dotenv
django-admin startproject superLearning
cd superLearning
python manage.py migrate
python manage.py createsuperuser
```

Run: `setup.bat`

---

## Summary

✅ Create virtual environment
✅ Activate venv before work
✅ Install Django and packages
✅ Create Django project
✅ Create Django app
✅ Register app in settings.py
✅ Run migrations
✅ Create superuser
✅ Run development server
✅ Visit localhost:8000 to test

---

## Next Steps

After setup, read:
1. **01_start.md** - Understand project structure
2. **02_templates.md** - Create HTML templates
3. **06_models.md** - Create database models

