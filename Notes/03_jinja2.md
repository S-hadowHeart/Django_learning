# Django Template Language (DTL) & Jinja2 - Complete Guide

## DTL vs Jinja2

### Django Template Language (DTL)

- **DTL** = Django's built-in template engine
- Used by default in Django
- Simpler syntax 
- Limited features by design
- **File**: Use DTL (recommended for beginners)

### Jinja2

- **Jinja2** = Powerful templating engine
- More powerful than DTL
- Familiar if you use other frameworks
- Must install separately: `pip install jinja2`
- **File**: Can use for advanced projects

### In This Guide

We focus on **DTL** (Django Template Language) - it's what comes with Django

---

## DTL Syntax & Features

### 1. Variables

Output variables from context:

```html
{{ variable }}
{{ object.attribute }}
{{ list.0 }}           <!-- First item -->
{{ dict.key }}
```

**Example**:
```html
<h1>{{ hero.name }}</h1>
<p>Age: {{ hero.age }}</p>
<p>Phone: {{ hero.phone|default:"Not provided" }}</p>
```

---

## 2. Filters

Transform data for display:

```html
{{ value|filter_name }}
{{ value|filter_name:"argument" }}
```

### Common Filters

| Filter | Use | Example |
|--------|-----|---------|
| `upper` | Uppercase | `{{ name\|upper }}` |
| `lower` | Lowercase | `{{ name\|lower }}` |
| `title` | Title case | `{{ text\|title }}` |
| `capfirst` | Capitalize first letter | `{{ text\|capfirst }}` |
| `truncatewords` | Shorten text | `{{ text\|truncatewords:5 }}` |
| `length` | Get length | `{{ list\|length }}` |
| `default` | Default if empty | `{{ value\|default:"N/A" }}` |
| `date` | Format date | `{{ date\|date:"Y-m-d" }}` |
| `floatformat` | Format decimal | `{{ price\|floatformat:2 }}` |
| `add` | Add number | `{{ num\|add:10 }}` |
| `slugify` | Make URL-friendly | `{{ title\|slugify }}` |
| `join` | Join list | `{{ list\|join:", " }}` |
| `first` | First item | `{{ list\|first }}` |
| `last` | Last item | `{{ list\|last }}` |
| `reverse` | Reverse order | `{{ list\|reverse }}` |
| `divisibleby` | Check if divisible | `{{ num\|divisibleby:2 }}` |

### Filter Examples

```html
{{ "hello"|upper }}              ➜ HELLO
{{ "HELLO"|lower }}              ➜ hello
{{ "hello world"|title }}        ➜ Hello World
{{ "hello world!"|truncatewords:1 }} ➜ hello ...
{{ items|length }}              ➜ 5
{{ bio|default:"No bio" }}      ➜ Bio or "No bio"
{{ date|date:"d/m/Y" }}         ➜ 15/02/2026
{{ 3.14159|floatformat:2 }}     ➜ 3.14
{{ "some title"|slugify }}      ➜ some-title
```

### Chaining Filters

Apply multiple filters:

```html
{{ text|upper|truncatewords:3 }}     <!-- Uppercase then truncate -->
{{ date|date:"Y-m-d"|upper }}        <!-- Format then uppercase -->
```

---

## 3. Tags

Control template logic:

### For Loop

```html
{% for item in items %}
    <p>{{ item }}</p>
{% endfor %}
```

**With empty**:
```html
{% for hero in heroes %}
    <p>{{ hero.name }}</p>
{% empty %}
    <p>No heroes found</p>
{% endfor %}
```

**Loop counter**:
```html
{% for hero in heroes %}
    <p>{{ forloop.counter }}: {{ hero.name }}</p>
{% endfor %}
```

**forloop variables**:
- `forloop.counter` - 1, 2, 3...
- `forloop.counter0` - 0, 1, 2...
- `forloop.first` - True on first item
- `forloop.last` - True on last item
- `forloop.length` - Total items

```html
{% for hero in heroes %}
    {% if forloop.first %}<ul>{% endif %}
    <li>{{ hero.name }}</li>
    {% if forloop.last %}</ul>{% endif %}
{% endfor %}
```

### If Statement

```html
{% if user.is_authenticated %}
    <p>Welcome, {{ user.name }}!</p>
{% elif user.is_staff %}
    <p>Welcome, staff!</p>
{% else %}
    <p>Please login</p>
{% endif %}
```

**Comparisons**:
```html
{% if age >= 18 %}
    <p>Adult</p>
{% endif %}

{% if name == "Tony" %}
    <p>That's Iron Man!</p>
{% endif %}

{% if items %}
    <p>Items exist</p>
{% endif %}
```

**Logic**:
```html
{% if age >= 18 and gender == "M" %}
    <p>Adult male</p>
{% endif %}

{% if status == "active" or status == "pending" %}
    <p>Active or pending</p>
{% endif %}

{% if not user.is_authenticated %}
    <p>Not logged in</p>
{% endif %}
```

### URL Tag

Generate URLs dynamically:

```html
<!-- View with: path('', views.home, name='home') -->
<a href="{% url 'home' %}">Home</a>

<!-- With parameters: path('hero/<int:id>/', views.detail, name='detail') -->
<a href="{% url 'detail' hero.id %}">View {{ hero.name }}</a>

<!-- Multiple parameters -->
<a href="{% url 'search' keyword='iron' %}">Search Iron</a>
```

### Load Tag

Load template tags/filters:

```html
{% load static %}
{% load humanize %}  <!-- Makes numbers readable -->

<img src="{% static 'images/logo.png' %}">
<p>{{ count|intcomma }}</p>  <!-- 1000 ➜ 1,000 -->
```

### Include Tag

Include another template:

```html
<!-- Include partial template -->
{% include "header.html" %}

<!-- With variables -->
{% include "card.html" with hero=hero %}

<!-- Add only variable -->
{% include "item.html" with item=obj %}
```

### Block Tag

For template inheritance:

```html
<!-- base.html -->
{% block content %}
    Default content
{% endblock %}

<!-- child.html -->
{% extends "base.html" %}
{% block content %}
    Custom content
{% endblock %}
```

---

## 4. Custom Template Tags

Create custom tags for reuse:

### Create Template Tag File

**File**: `ironman/templatetags/custom_tags.py`

```python
from django import template

register = template.Library()

@register.filter
def stars(rating):
    """Convert rating number to stars"""
    return "⭐" * rating

@register.simple_tag
def multiply(a, b):
    """Multiply two numbers"""
    return a * b
```

### Use Custom Tag

```html
{% load custom_tags %}

<!-- Using filter -->
<p>{{ review.rating|stars }}</p>  ➜ ⭐⭐⭐⭐⭐

<!-- Using tag -->
<p>Result: {% multiply 5 10 %}</p>  ➜ Result: 50
```

---

## 5. Template Inheritance

### Base Template

**File**: `templates/base.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Site{% endblock %}</title>
    {% block extra_head %}{% endblock %}
</head>
<body>
    <header>Site Header</header>
    
    <main>
        {% block content %}
        {% endblock %}
    </main>
    
    <footer>Site Footer</footer>
</body>
</html>
```

### Child Template

**File**: `templates/iron_index.html`

```html
{% extends "base.html" %}

{% block title %}Heroes - My Site{% endblock %}

{% block extra_head %}
    <script src="..."></script>
{% endblock %}

{% block content %}
    <h1>All Heroes</h1>
    <ul>
        {% for hero in heroes %}
            <li>{{ hero.name }}</li>
        {% endfor %}
    </ul>
{% endblock %}
```

**Result**: Full HTML structure from base with child content

---

## 6. Comments

```html
{# Single line comment #}

{# Multi-line comment:
   This explains the code
   on multiple lines
#}

<!-- HTML comment (shown in source) -->
```

---

## Advanced DTL Features

### Context Variables

Available in all templates:

```html
{{ request }}            <!-- Current request -->
{{ request.user }}       <!-- Logged-in user -->
{{ request.method }}     <!-- GET, POST, etc. -->
{{ request.path }}       <!-- Current URL path -->
```

### CSRF Token

For secure forms:

```html
{% csrf_token %}
```

### Date Formatting

```html
{{ date_field }}                 ➜ 2026-02-15 12:30:45
{{ date_field|date:"Y-m-d" }}   ➜ 2026-02-15
{{ date_field|date:"d/M/y" }}   ➜ 15/Feb/26
{{ date_field|date:"D, d M Y" }} ➜ Sun, 15 Feb 2026
```

---

## Jinja2 Installation (Optional)

If you want to use Jinja2 instead:

```bash
pip install jinja2
```

**Add to settings.py**:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.jinja2.Jinja2',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
    }
]
```

### Jinja2 Syntax (Different from DTL)

```jinja2
{# Comment #}

{{ variable }}      <!-- Same as DTL -->

{# Different: no pipe for filters #}
{{ name.upper() }}  <!-- Method call instead of filter -->

{# Different: no tags, more like Python #}
{% if x > 5 %}
    ...
{% endif %}

{# Loops #}
{% for item in items %}
    {{ loop.index }} - {{ item }}
{% endfor %}
```

**Note**: We recommend sticking with DTL for Django beginners

---

## Template Tips & Tricks

### Check if List is Empty

```html
{% if heroes %}
    <ul>
        {% for hero in heroes %}
            <li>{{ hero.name }}</li>
        {% endfor %}
    </ul>
{% else %}
    <p>No heroes found</p>
{% endif %}
```

### Pagination Info

```html
{% if page_obj.has_previous %}
    <a href="?page=1">First</a>
    <a href="?page={{ page_obj.previous_page_number }}">Previous</a>
{% endif %}

<span>Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span>

{% if page_obj.has_next %}
    <a href="?page={{ page_obj.next_page_number }}">Next</a>
    <a href="?page={{ page_obj.paginator.num_pages }}">Last</a>
{% endif %}
```

### Check User Permissions

```html
{% if user.is_authenticated %}
    <p>Logged in as {{ user.username }}</p>
{% endif %}

{% if user.is_staff %}
    <a href="/admin/">Admin Panel</a>
{% endif %}
```

---

## Common Template Patterns

### Hero List
```html
{% for hero in heroes %}
    <div class="hero">
        <h2>{{ hero.name }}</h2>
        <p>Age: {{ hero.age }}</p>
    </div>
{% empty %}
    <p>No heroes</p>
{% endfor %}
```

### Form Display
```html
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button>Submit</button>
</form>
```

### Conditional CSS
```html
<div class="hero {% if hero.age >= 30 %}adult{% else %}young{% endif %}">
    {{ hero.name }}
</div>
```

---

## Summary

✅ DTL = Django's built-in template language
✅ Use `{{ variable }}` for output
✅ Use `{{ value|filter }}` for data formatting
✅ Use `{% tag %}` for logic control
✅ Use `{% for %}` and `{% if %}` for loops and conditions
✅ Use  `{% url %}` for dynamic URLs
✅ Use `{% include %}` to reuse templates
✅ Use `{% extends %}` for template inheritance
✅ Use `{% load %}` for custom tags
✅ Chain filters for complex transformations
✅ Comment with `{# #}`

---

## Next Steps

1. **Read 02_templates.md** - Review template basics
2. **Read 04_tailwind.md** - Learn CSS framework
3. **Read 06_models.md** - Learn data structure
