# Django Project Structure & First Steps - Complete Guide

## What You Have After Setup

After running `django-admin startproject superLearning`, you have:

```
superLearning/              # Project root
├── superLearning/          # Settings folder
│   ├── __init__.py        
│   ├── settings.py        # 👈 Main configuration
│   ├── urls.py            # 👈 Main URL routing
│   ├── asgi.py            # For production servers
│   ├── wsgi.py            # For production servers
│   └── __pycache__/       # Python cache files
├── manage.py              # 👈 Command runner (IMPORTANT)
└── db.sqlite3             # Database (created after migrate)
```

---

## File Breakdown

### manage.py - The Command Runner

**What**: Python script for management commands
**Located**: Root level (next to superLearning/ folder)
**Usage**: Always run like `python manage.py <command>`

```bash
# Examples
python manage.py runserver
python manage.py migrate
python manage.py startapp appname
python manage.py createsuperuser
```

### settings.py - Project Configuration

**What**: Main settings for entire project
**Located**: `superLearning/settings.py`
**Contains**:
- Installed apps
- Database config
- Static files location
- Allowed hosts
- Security settings

### urls.py - URL Routing (Main)

**What**: Maps URLs to views (what to show)
**Located**: `superLearning/urls.py`
**Example**:
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('ironman.urls')),  # App URLs
]
```

### asgi.py & wsgi.py - Production Servers

**What**: Interface for production web servers (Gunicorn, uWSGI)
**Located**: `superLearning/asgi.py` and `superLearning/wsgi.py`
**When used**: Deployment only
**During development**: Ignore these

---

## Project vs App vs Folder

### Project Level
```
superLearning/              # 👈 Project level (many apps)
├── ironman/              # An app
├── users/                # Another app  
├── products/             # Another app
└── manage.py
```

### Individual App

After `python manage.py startapp ironman`:

```
ironman/                  # 👈 App level (one feature)
├── migrations/
├── __init__.py
├── admin.py             # Register in admin panel
├── apps.py              # App configuration
├── models.py            # 👈 Database models (IMPORTANT)
├── tests.py
├── urls.py              # 👈 App URL routing (IMPORTANT)
├── views.py             # 👈 View functions/classes (IMPORTANT)
└── templates/           # 👈 HTML files (IMPORTANT)
```

---

## Key Workflow

### Step 1: Create Model (Database)
**File**: `ironman/models.py`
```python
from django.db import models

class IronMan(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
```

### Step 2: Create Migration
```bash
python manage.py makemigrations
```
Creates: `migrations/0001_initial.py`

### Step 3: Apply Migration
```bash
python manage.py migrate
```
Creates database table in `db.sqlite3`

### Step 4: Create View (Logic)
**File**: `ironman/views.py`
```python
from django.shortcuts import render
from .models import IronMan

def home(request):
    heroes = IronMan.objects.all()
    return render(request, 'index.html', {'heroes': heroes})
```

### Step 5: Create URL Route
**File**: `ironman/urls.py`
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
```

### Step 6: Include in Main URLs
**File**: `superLearning/urls.py`
```python
# Add to urlpatterns:
path('', include('ironman.urls')),  # Your app routes
```

### Step 7: Create Template (HTML)
**File**: `ironman/templates/index.html`
```html
<h1>Heroes</h1>
{% for hero in heroes %}
    <p>{{ hero.name }} - {{ hero.age }}</p>
{% endfor %}
```

### Step 8: Register in Admin
**File**: `ironman/admin.py`
```python
from django.contrib import admin
from .models import IronMan

admin.site.register(IronMan)
```

### Step 9: Test
```bash
python manage.py runserver
# Visit: http://localhost:8000/
# Visit: http://localhost:8000/admin/
```

---

## Complete Project Flow

```
User visits URL
    ↓
Django checks urls.py (which view to call?)
    ↓
View function executes (ironman/views.py)
    ↓
View queries database (models.py)
    ↓
View renders HTML template (templates/)
    ↓
HTML sent to user's browser
    ↓
User sees webpage
```

---

## Directory Structure After Setup

```
superLearning/
├── superLearning/          # Project config
│   ├── settings.py         # Configure: INSTALLED_APPS, DATABASES, etc.
│   ├── urls.py             # Route: path('', include('ironman.urls'))
│   ├── wsgi.py
│   └── asgi.py
│
├── ironman/                # Your first app
│   ├── migrations/         # Database changes
│   ├── templates/          # HTML files
│   │   └── index.html
│   ├── static/             # CSS, JS, images
│   │   └── style.css
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL routing
│   ├── admin.py            # Admin setup
│   ├── tests.py
│   └── apps.py
│
├── manage.py               # Command runner
└── db.sqlite3              # Database
```

---

## Configuration in settings.py

### Add Your App
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'ironman',  # 👈 Add this
]
```

### Configure Database
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### Static Files
```python
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

### Media Files (Uploads)
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### Allowed Hosts
```python
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
```

---

## Common Commands Reference

```bash
# Development server
python manage.py runserver
python manage.py runserver 8001        # Different port

# Database
python manage.py makemigrations        # Create changes
python manage.py migrate               # Apply changes
python manage.py migrate app appname   # Specific app

# Create admin user
python manage.py createsuperuser

# Create app
python manage.py startapp appname

# Database shell
python manage.py shell                 # Python shell with Django

# Clear database
python manage.py flush                 # Dangerous! Deletes all data

# Create test data
python manage.py loaddata fixture.json

# Export test data
python manage.py dumpdata > fixture.json

# Check installed apps
python manage.py check
```

---

## First Test: Create & View Data

### Step 1: Create Model
```python
# ironman/models.py
from django.db import models

class IronMan(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    
    def __str__(self):
        return self.name
```

### Step 2: Migrate
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### Step 3: Register in Admin
```python
# ironman/admin.py
from django.contrib import admin
from .models import IronMan

admin.site.register(IronMan)
```

### Step 4: Run Server & Test
```bash
python manage.py runserver
# Visit: http://localhost:8000/admin/
# Login and add a hero
```

---

## Troubleshooting

### AppRegistryNotReady Error
**Cause**: Django not properly configured
**Solution**: Always run in virtual environment with `python manage.py`

### Django Not Found
**Cause**: Django not installed
**Solution**: `pip install Django` (in activated venv)

### Database Errors
**Cause**: Forgot to migrate
**Solution**: `python manage.py migrate`

### Admin won't load
**Cause**: Model not registered
**Solution**: Add `admin.site.register(Model)` in admin.py

### Static files not loading
**Cause**: Not collected or DEBUG=False
**Solution**: 
```bash
python manage.py collectstatic
```

---

## Key Concepts

### MVC Pattern (Model-View-Controller)
- **Model** = Database (models.py)
- **View** = Logic (views.py)
- **Controller** = URLs (urls.py)

### MTV Pattern (Django's version)
- **Model** = Database
- **Template** = HTML (templates folder)
- **View** = Logic

### Request-Response Cycle
```
User request
    ↓
URLs route request
    ↓
View processes request
    ↓
Model queries database
    ↓
Template renders HTML
    ↓
Response sent to user
```

---

## Summary

✅ Project and app are different levels
✅ manage.py runs all commands
✅ settings.py has main configuration
✅ urls.py routes requests
✅ models.py defines database
✅ views.py contains logic
✅ templates/ stores HTML
✅ Always add app to INSTALLED_APPS
✅ Always migrate after model changes
✅ Test everything at localhost:8000

---

## Next Steps

1. Read **02_templates.md** - Learn HTML templating
2. Read **06_models.md** - Learn about models in detail
3. Read **02_templates.md** - Create templates

