# Django with Tailwind CSS - Complete Guide

## What is Tailwind CSS?

- **Tailwind** = Utility-first CSS framework
- Built-in utility classes for styling
- Smaller file size than Bootstrap
- Highly customizable
- Modern and popular in 2024

---

## Installation

### Step 1: Install django-tailwind

```bash
pip install 'django-tailwind[cookiecutter]'
```

### Step 2: Initialize Tailwind

```bash
python manage.py tailwind init
```

Creates:
- `theme/` app folder
- `theme/templates/` with base template
- `theme/static/` with CSS

### Project Structure After Init

```
superLearning/
├── theme/                      # Tailwind app (created)
│   ├── static/
│   │   └── src/
│   │       └── styles.css     # Input CSS
│   ├── templates/
│   │   └── base.html          # Base template
│   ├── apps.py
│   └── __init__.py
│
├── ironman/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   └── ...
│
└── settings.py
```

---

## Settings Configuration

### Add to INSTALLED_APPS

**File**: `superLearning/settings.py`

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'tailwind',        # ← Add this
    'theme',           # ← Add this
    'ironman',         # Your apps
]
```

### Add Tailwind App Name

```python
TAILWIND_APP_NAME = 'theme'
```

### Optional: Add Live Reload Ports

```python
INSTALLED_APPS = [
    # ...
    'django_browser_reload',  # Hot reload (requires: pip install django-browser-reload)
]

TAILWIND_IPS = ['127.0.0.1']
```

---

## Running Tailwind

### Start Tailwind Build Process

```bash
# Terminal 1: Tailwind compilation
python manage.py tailwind start
```

Keep this running during development - watches for changes

### Start Django Server

```bash
# Terminal 2: Django server
python manage.py runserver
```

Now open `http://localhost:8000/`

### Production Build

When deploying:

```bash
python manage.py tailwind build
```

Minimizes CSS for production

---

## Using Tailwind in Templates

### Load Tailwind Tags

**File**: `templates/base.html`

```html
{% load static tailwind_tags %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Site{% endblock %}</title>
    {% tailwind_css %}  <!-- ← Tailwind CSS -->
</head>
<body>
    <!-- Content -->
    {% block content %}{% endblock %}
</body>
</html>
```

### Basic Tailwind Classes

```html
<!-- Text -->
<p class="text-lg text-gray-700 font-bold">
    Styled text
</p>

<!-- Colors -->
<div class="bg-blue-500 text-white p-4">
    Blue background with white text
</div>

<!-- Layout -->
<div class="flex gap-4">
    <div class="w-1/4">Sidebar</div>
    <div class="w-3/4">Main content</div>
</div>

<!-- Responsive -->
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
    <div>Card 1</div>
    <div>Card 2</div>
    <div>Card 3</div>
</div>
```

---

## Tailwind CSS Examples

### Complete Hero List

```html
{% extends "base.html" %}

{% block title %}Heroes{% endblock %}

{% block content %}
<div class="container mx-auto px-4 py-8">
    <h1 class="text-4xl font-bold mb-8 text-center">
        Our Heroes
    </h1>
    
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {% for hero in heroes %}
        <div class="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition">
            <h2 class="text-2xl font-bold mb-2 text-blue-600">
                {{ hero.name }}
            </h2>
            <p class="text-gray-600 mb-2">
                <span class="font-semibold">Age:</span> {{ hero.age }}
            </p>
            <p class="text-gray-600 mb-4">
                <span class="font-semibold">Hobby:</span> {{ hero.hobby }}
            </p>
            <a href="{% url 'detail' hero.id %}" 
               class="inline-block bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded">
                View Details
            </a>
        </div>
        {% empty %}
        <div class="col-span-full bg-yellow-100 border border-yellow-400 text-yellow-700 px-4 py-3 rounded">
            No heroes found
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
```

### Form Example

```html
{% extends "base.html" %}

{% block title %}Add Hero{% endblock %}

{% block content %}
<div class="container mx-auto px-4 py-8 max-w-2xl">
    <h1 class="text-3xl font-bold mb-6">Add Hero</h1>
    
    <form method="post" class="bg-white shadow-md rounded-lg p-6">
        {% csrf_token %}
        
        {% if form.non_field_errors %}
        <div class="mb-4 bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {{ form.non_field_errors }}
        </div>
        {% endif %}
        
        {% for field in form %}
        <div class="mb-4">
            <label class="block text-gray-700 font-bold mb-2">
                {{ field.label }}
            </label>
            {{ field }}
            {% if field.errors %}
            <div class="text-red-600 text-sm mt-1">
                {{ field.errors }}
            </div>
            {% endif %}
        </div>
        {% endfor %}
        
        <button type="submit" 
                class="bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded">
            Add Hero
        </button>
    </form>
</div>
{% endblock %}
```

---

## Common Tailwind Classes

### Spacing
```html
<!-- Padding -->
<div class="p-4">                  <!-- All sides -->
<div class="px-4 py-8">            <!-- X (left/right) and Y (top/bottom) -->
<div class="pt-2 pb-4 pl-6 pr-8">  <!-- Individual sides -->

<!-- Margin -->
<div class="m-4">                  <!-- Margin all sides -->
<div class="mx-auto">              <!-- Center horizontally -->
<div class="mt-4 mb-8">            <!-- Top and bottom margins -->
```

### Text
```html
<p class="text-gray-700">          <!-- Text color -->
<p class="text-lg">                <!-- Size: sm, base, lg, xl, 2xl... -->
<p class="font-bold">              <!-- Weight: thin, light, normal, semibold, bold... -->
<p class="uppercase">              <!-- Transform: uppercase, lowercase, capitalize -->
<p class="text-center">            <!-- Alignment: left, center, right, justify -->
<p class="line-clamp-2">           <!-- Clamp to 2 lines -->
```

### Layout
```html
<!-- Flexbox -->
<div class="flex gap-4">           <!-- Flex with gap -->
<div class="flex-row">             <!-- Horizontal (default) -->
<div class="flex-col">             <!-- Vertical -->
<div class="justify-center">       <!-- Center horizontally -->
<div class="items-center">         <!-- Center vertically -->

<!-- Grid -->
<div class="grid grid-cols-3">     <!-- 3 columns -->
<div class="gap-4">                <!-- Gap between items -->
```

### Colors
```html
<!-- Background -->
<div class="bg-blue-500">
<div class="bg-red-100">
<div class="bg-gray-900">

<!-- Text color -->
<p class="text-white">
<p class="text-green-600">

<!-- Border -->
<div class="border border-gray-300">
<div class="border-2 border-blue-500">
```

### Responsive
```html
<!-- Mobile first -->
<div class="text-sm md:text-base lg:text-lg">
<div class="block md:flex">        <!-- Block on mobile, flex on tablet+ -->
<div class="grid-cols-1 md:grid-cols-2 lg:grid-cols-3">
<div class="hidden lg:block">       <!-- Hide on mobile, show on desktop -->
```

### Shadows & Hover
```html
<div class="shadow">               <!-- shadow-sm, shadow-md, shadow-lg, shadow-2xl -->
<div class="hover:shadow-lg">      <!-- On hover -->
<div class="hover:bg-blue-600">    <!-- Hover background -->
<div class="transition">           <!-- Smooth transition -->
```

### Rounded Corners
```html
<div class="rounded">              <!-- rounded, rounded-md, rounded-lg, rounded-full -->
<div class="rounded-lg">
<div class="rounded-full">         <!-- Circle -->
```

---

## Tailwind Configuration

### Customize Tailwind

**File**: `theme/tailwind.config.js`

```javascript
module.exports = {
  content: [
    // Your templates
    "../templates/**/*.html",
    "../../templates/**/*.html",
    "../../ironman/templates/**/*.html",
    "../../*/templates/**/*.html",
  ],
  theme: {
    extend: {
      colors: {
        'hero-blue': '#1e40af',
        'hero-red': '#dc2626',
      },
      fontFamily: {
        'hero': ['Courier New', 'monospace'],
      },
    },
  },
  plugins: [],
}
```

### Custom CSS

**File**: `theme/static/src/styles.css`

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Custom components */
@layer components {
  .btn {
    @apply px-4 py-2 rounded font-bold transition;
  }
  
  .btn-primary {
    @apply btn bg-blue-500 text-white hover:bg-blue-600;
  }
  
  .btn-secondary {
    @apply btn bg-gray-200 text-gray-800 hover:bg-gray-300;
  }
  
  .card {
    @apply bg-white rounded-lg shadow-md p-6;
  }
  
  .card:hover {
    @apply shadow-lg transition;
  }
}
```

### Use Custom Components

```html
<button class="btn-primary">Click me</button>
<div class="card">Content here</div>
```

---

## Deployment

### Production Build

Before deploying:

```bash
# Minify CSS for production
python manage.py tailwind build
```

### settings.py for Production

```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']

# Collect static files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# CSS minification happens automatically
```

### Collect Statics

```bash
python manage.py collectstatic
```

---

## Alternatives to Tailwind

### Bootstrap
```html
<div class="container">
    <div class="row">
        <div class="col-md-6">Column</div>
    </div>
</div>
```

### Bulma
```html
<div class="container">
    <div class="columns">
        <div class="column is-half">Column</div>
    </div>
</div>
```

---

## Tips & Tricks

### Responsive Design First
- Start with mobile: `<div class="text-sm"`
- Add tablet: `md:text-base`
- Add desktop: `lg:text-lg`

### Dark Mode (Optional)
```html
<!-- In config -->
darkMode: 'class',

<!-- In template -->
<div class="bg-white dark:bg-gray-900">
    Content
</div>
```

### Debugging
- Use `tailwind.config.js` to check content paths
- Browser DevTools to inspect classes
- Check if CSS file linked in template

---

## Complete Example

### View
```python
def hero_list(request):
    heroes = Hero.objects.all()
    return render(request, 'heroes/list.html', {'heroes': heroes})
```

### Template
```html
{% extends "base.html" %}

{% block content %}
<div class="container mx-auto px-4 py-8">
    <h1 class="text-4xl font-bold mb-8">Heroes</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {% for hero in heroes %}
        <div class="card hover:shadow-lg">
            <h2 class="text-xl font-bold">{{ hero.name }}</h2>
            <p class="text-gray-600">Age: {{ hero.age }}</p>
            <button class="btn-primary mt-4">View</button>
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
```

---

## Summary

✅ Install: `pip install django-tailwind[cookiecutter]`
✅ Initialize: `python manage.py tailwind init`
✅ Config: Add 'tailwind' and 'theme' to INSTALLED_APPS
✅ Run: `python manage.py tailwind start` (in one terminal)
✅ Then: `python manage.py runserver` (in another terminal)
✅ Use: `{% tailwind_css %}` in base template
✅ Style: Use Tailwind utility classes
✅ Build: `python manage.py tailwind build` for production
✅ Classes: text-lg, bg-blue-500, grid-cols-3, etc.
✅ Responsive: md:grid-cols-2, lg:grid-cols-3, etc.

---

