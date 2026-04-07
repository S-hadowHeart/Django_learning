# Django Templates & Static Files - Complete Guide

## What are Templates?

- **Template** = HTML file with Django placeholders
- Contains HTML markup + Django template tags
- Shows data from views/database
- Located in `templates/` folder

---

## Template Folder Structure

### Where to Create Templates?

Create `templates/` folder in your app:

```
ironman/
├── templates/              # 👈 Create this folder
│   ├── iron_index.html    # Template files go here
│   ├── iron_detail.html
│   └── base.html          # Base for all templates
├── models.py
├── views.py
└── urls.py
```

### Multiple Apps - Nested Templates

Django looks for templates in all INSTALLED_APPS

**Best practice**: Nest templates to avoid conflicts

```
ironman/
└── templates/
    └── ironman/           # App name folder
        ├── index.html
        └── detail.html

users/
└── templates/
    └── users/
        └── profile.html
```

---

## Creating Your First Template

### Step 1: Create HTML File

**File**: `ironman/templates/iron_index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Heroes</title>
</head>
<body>
    <h1>Our Heroes</h1>
    <ul>
        {% for hero in heroes %}
            <li>{{ hero.name }} - Age {{ hero.age }}</li>
        {% endfor %}
    </ul>
</body>
</html>
```

### Step 2: Create View

**File**: `ironman/views.py`

```python
from django.shortcuts import render
from .models import IronMan

def home(request):
    # Get data from database
    heroes = IronMan.objects.all()
    
    # Pass to template
    context = {'heroes': heroes}
    
    # Render template with data
    return render(request, 'iron_index.html', context)
```

### Step 3: Create URL

**File**: `ironman/urls.py`

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
```

### Step 4: Include in Main URLs

**File**: `superLearning/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('ironman.urls')),  # Add this
]
```

### Step 5: Run & Visit

```bash
python manage.py runserver
# Visit: http://localhost:8000/
```

---

## Static Files (CSS, JS, Images)

### What are Static Files?

- **Static files** = CSS, JavaScript, images, fonts
- Don't change (unlike templates which use variables)
- Located in `static/` folder

### Create Static Folder

```
ironman/
├── static/                # 👈 Create this folder
│   ├── style.css         # CSS files
│   ├── script.js         # JavaScript files
│   └── images/           # Images
│       └── logo.png
├── templates/
├── models.py
├── views.py
└── urls.py
```

### Best Practice: Nested Static

```
ironman/
└── static/
    └── ironman/          # App name folder
        ├── style.css
        ├── script.js
        └── images/
```

### Using Static Files in Template

```html
{% load static %}
<!DOCTYPE html>
<html>
<head>
    {# Load static files #}
    <link rel="stylesheet" href="{% static 'ironman/style.css' %}">
</head>
<body>
    <img src="{% static 'ironman/images/logo.png' %}" alt="Logo">
    <script src="{% static 'ironman/script.js' %}"></script>
</body>
</html>
```

### CSS Example

**File**: `ironman/static/ironman/style.css`

```css
body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 20px;
}

h1 {
    color: #333;
}

ul {
    list-style: none;
    padding: 0;
}

li {
    padding: 10px;
    background: #f0f0f0;
    margin: 5px 0;
    border-radius: 5px;
}
```

### Development Settings

In `settings.py`, make sure:

```python
INSTALLED_APPS = [
    # ...
    'django.contrib.staticfiles',  # ← Must be here
]

STATIC_URL = '/static/'
```

### Serving Static Files in Development

Django auto-serves static files during `python manage.py runserver`

**No extra steps needed!**

---

## Template Syntax (Django Template Language)

### Variables

Show data from context:

```html
{{ variable_name }}
{{ hero.name }}
{{ hero.age }}
```

### Filters

Modify data display:

```html
{{ text|upper }}              <!-- Uppercase -->
{{ text|lower }}              <!-- Lowercase -->
{{ text|title }}              <!-- Title Case -->
{{ text|truncatewords:5 }}    <!-- First 5 words -->
{{ number|add:10 }}           <!-- Add 10 to number -->
{{ list|length }}             <!-- Length of list -->
{{ value|default:"N/A" }}     <!-- Default if None -->
{{ date|date:"Y-m-d" }}       <!-- Format date -->
```

### For Loops

Loop through data:

```html
{% for hero in heroes %}
    <p>{{ hero.name }}</p>
{% empty %}
    <p>No heroes found</p>
{% endfor %}
```

### If Statements

Conditional display:

```html
{% if user.is_authenticated %}
    <p>Welcome, {{ user.name }}!</p>
{% elif user.is_staff %}
    <p>Welcome, staff member!</p>
{% else %}
    <p>Please login</p>
{% endif %}
```

### URL Reverse

Generate URLs dynamically:

```html
<a href="{% url 'home' %}">Home</a>
<a href="{% url 'detail' hero.id %}">View Hero</a>
```

### Comments

```html
{# This is a comment #}
{# Multi-line comment
    goes here #}
```

---

## Error Handling

### 404 Not Found

When template or view doesn't exist

**Fix**:
- Check template path
- Check file spelling
- Check `{% load static %}` if loading static files

### Template Syntax Errors

Common errors:

```html
<!-- ❌ Wrong: Missing quotes -->
<a href={% url home %}>Wrong</a>

<!-- ✅ Right: Has quotes -->
<a href="{% url 'home' %}">Right</a>

<!-- ❌ Wrong: No context key -->
{{ hero.nonexistent }}  <!-- Django ignores missing properties -->

<!-- ✅ Right: Use default -->
{{ hero.nonexistent|default:"Unknown" }}
```

### Debug Mode

**Enable in settings.py**:

```python
DEBUG = True  # Shows detailed errors in development
```

**Disable in production**:

```python
DEBUG = False  # Security: hides error details
```

### Common Errors

```
TemplateDoesNotExist
→ Template file not found or wrong path

TypeError in template
→ Filter or tag used incorrectly

VariableDoesNotExist
→ Variable not in context (usually safe)
```

---

## Template Inheritance (Base Templates)

### Create Base Template

**File**: `templates/base.html`

```html
<!DOCTYPE html>
<html>
<head>
    {% load static %}
    <link rel="stylesheet" href="{% static 'style.css' %}">
    <title>{% block title %}My Site{% endblock %}</title>
</head>
<body>
    <header>
        <h1>Heroes Site</h1>
        <nav>
            <a href="{% url 'home' %}">Home</a>
            <a href="{% url 'about' %}">About</a>
        </nav>
    </header>

    <main>
        {% block content %}
        <!-- Child template content goes here -->
        {% endblock %}
    </main>

    <footer>
        <p>&copy; 2024 Heroes Site</p>
    </footer>
</body>
</html>
```

### Extend Base Template

**File**: `templates/iron_index.html`

```html
{% extends "base.html" %}

{% block title %}Heroes - My Site{% endblock %}

{% block content %}
    <h1>All Heroes</h1>
    <ul>
        {% for hero in heroes %}
            <li>{{ hero.name }} - {{ hero.age }}</li>
        {% endfor %}
    </ul>
{% endblock %}
```

---

## Context Data from View

### Pass Data to Template

```python
# views.py
def home(request):
    heroes = IronMan.objects.all()
    site_name = "Hero App"
    
    context = {
        'heroes': heroes,
        'site_name': site_name,
    }
    
    return render(request, 'iron_index.html', context)
```

### Access in Template

```html
<!-- iron_index.html -->
<h1>{{ site_name }}</h1>
<div>Found {{ heroes|length }} heroes</div>
```

---

## Best Practices

### Template Organization
✅ Use templates/ folder in each app
✅ Nested structure (templates/appname/)
✅ Create base.html for common HTML
✅ Extend base for consistent look

### Static Files
✅ Use static/ folder in each app
✅ Nested structure (static/appname/)
✅ Always use `{% load static %}`
✅ Use `{% static %}`  for file paths

### Error Handling
✅ Use `|default` filter for uncertain data
✅ Use `{% empty %}` in loops
✅ Check context variables exist
✅ Enable DEBUG=True during development

### Performance
✅ Use `select_related()` for ForeignKey (see note 10)
✅ Cache expensive queries
✅ Don't do complex logic in templates
✅ Use `@cache_page` decorator for views

---

## Complete Example

### Model
```python
# models.py
class Hero(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
```

### View
```python
# views.py
def hero_list(request):
    heroes = Hero.objects.all()
    return render(request, 'heroes/list.html', {'heroes': heroes})
```

### Template
```html
<!-- templates/heroes/list.html -->
{% extends "base.html" %}
{% load static %}

{% block title %}Heroes{% endblock %}

{% block content %}
    <div class="heroes">
        {% for hero in heroes %}
            <div class="hero-card">
                <h3>{{ hero.name }}</h3>
                <p>Age: {{ hero.age }}</p>
            </div>
        {% empty %}
            <p>No heroes yet</p>
        {% endfor %}
    </div>
{% endblock %}
```

### CSS
```css
/* static/heroes/style.css */
.heroes {
    display: grid;
    gap: 20px;
}

.hero-card {
    padding: 20px;
    border: 1px solid #ddd;
    border-radius: 5px;
}
```

---

## Summary

✅ Templates use HTML + Django tags
✅ Placed in `templates/` folder
✅ Data passed from views via context
✅ Static files in `static/` folder
✅ Use `{% load static %}` and `{% static %}`
✅ Use template inheritance for consistency
✅ Use filters for data formatting
✅ Handle errors with |default filter
✅ Organize templates by app
✅ Organize static files by app

---

## Next Steps

1. Read **03_jinja2.md** - Learn advanced template syntax
2. Read **04_tailwind.md** - Learn CSS framework
3. Read **06_models.md** - Create database models
