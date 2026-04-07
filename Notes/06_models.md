# Django Models - Complete Guide

## What is ORM (Object-Relational Mapping)?

- **ORM** = Bridge between Python objects and database tables
- Write Python code instead of SQL queries
- Automatically generates SQL queries from Python
- **Advantage**: Change database without changing code (PostgreSQL → MySQL → SQLite)

---

## What is a Model?

- **Model** = Python class that represents a database table
- Each model = One table in database
- Each attribute = One column in table
- Each instance = One row in table

### How to create a Model?

```python
from django.db import models

class IronMan(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    hobby = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
```

---

## Field Types in Django

### Text Fields
- **CharField** - Short text (e.g., name, email) - `max_length` required
- **TextField** - Long text (e.g., description, comments)
- **EmailField** - Email validation included
- **URLField** - URL validation included
- **SlugField** - URL-friendly text (no spaces, lowercase)

### Number Fields
- **IntegerField** - Whole numbers (-2147483648 to 2147483647)
- **PositiveIntegerField** - Only positive numbers
- **FloatField** - Decimal numbers
- **DecimalField** - Precise decimal (e.g., prices) - need `max_digits`, `decimal_places`

### Boolean & Choice Fields
- **BooleanField** - True/False values
- **ChoiceField** - Fixed list of options

```python
GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
]
gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
```

### Date & Time Fields
- **DateField** - Date only (YYYY-MM-DD)
- **TimeField** - Time only (HH:MM:SS)
- **DateTimeField** - Date and time
  - `auto_now=True` - Automatically update on every save
  - `auto_now_add=True` - Set only on creation

```python
created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)
```

### File Fields
- **FileField** - For any file upload
- **ImageField** - For image uploads only (requires Pillow library)
  - `upload_to='images/'` - Directory to save files

```python
image = models.ImageField(upload_to='images/')
```

---

## Field Options

```python
name = models.CharField(
    max_length=100,          # Required for CharField
    default='Unknown',       # Default value
    null=True,              # Allow NULL in database
    blank=True,             # Allow empty in forms
    unique=True,            # No duplicate values
    help_text='Full name',  # Help text in admin
)
```

---

## Meta Class Options

```python
class IronMan(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        verbose_name_plural = 'Iron Mans'
        ordering = ['-created_at']
        unique_together = [['name', 'age']]
```

---

## Validators

```python
from django.core.validators import MinValueValidator, MaxValueValidator

age = models.IntegerField(
    validators=[MinValueValidator(1), MaxValueValidator(120)]
)
```

---

## Model Methods

```python
class IronMan(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    def get_age_group(self):
        if self.age < 18:
            return "Teen"
        return "Adult"
```

---

## Handling Images

### Settings Configuration
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### URLs Configuration
```python
# superLearning/urls.py
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### In Model
```python
image = models.ImageField(upload_to='images/')
```

### In Template
```html
<img src="{{ hero.image.url }}" alt="{{ hero.name }}">
```

---

## Querying Models (objects.all() and objects.filter())

### Get All Records
```python
# Get all
all_heroes = IronMan.objects.all()

# Count
count = IronMan.objects.all().count()
```

### Filter Records (objects.filter())
```python
# Filter by exact match
male_heros = IronMan.objects.filter(gender='M')

# Filter with lookups
heros = IronMan.objects.filter(name__icontains='iron')

# Multiple filters (AND operation)
heros = IronMan.objects.filter(gender='M', age__gte=18)

# Exclude
young = IronMan.objects.exclude(age__gte=60)
```

### Get Single Record
```python
# Get exact object
hero = IronMan.objects.get(id=1)
hero = IronMan.objects.get(name='Tony Stark')

# Get or create
hero, created = IronMan.objects.get_or_create(
    name='Tony',
    defaults={'age': 50}
)
```

### Lookup Options
- `exact` - Exact match
- `iexact` - Case-insensitive
- `contains` - Contains text
- `icontains` - Case-insensitive contains
- `gt` - Greater than
- `gte` - Greater than or equal
- `lt` - Less than
- `lte` - Less than or equal
- `startswith` - Starts with text

---

## Django Migrations

### Steps
1. Create migration file: `python manage.py makemigrations`
2. Apply migration: `python manage.py migrate`
3. Check status: `python manage.py showmigrations`

---

## Summary

✅ Model = Python class for database table
✅ Use right field types
✅ Add `__str__()` method
✅ Use Meta class for options
✅ Use ORM queries (.filter(), .all(), .get())
✅ Run migrations after model changes
