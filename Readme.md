# Django Learning Project - Complete Guide

## 📚 Project Overview

This is a comprehensive Django learning project that demonstrates:
- **Models**: Creating databases with ORM
- **Relationships**: One-to-Many, One-to-One, Many-to-Many
- **Admin Panel**: Custom ModelAdmin, TabularInline, filtering
- **Forms**: ModelForms, validation, form rendering
- **Views**: Data filtering, querying with objects.filter()
- **ORM Queries**: Database operations without SQL

---

## 🗂️ Project Structure

```
superLearning/          # Main Django project
├── ironman/            # Main app
│   ├── models.py       # Database models (IronMan, Review, Certificate)
│   ├── forms.py        # Django forms with validation
│   ├── views.py        # View functions with filtering
│   ├── admin.py        # Admin panel configuration
│   ├── urls.py         # URL routing
│   └── templates/
│       └── ironman/    # App templates

Notes/                  # Complete learning documentation
├── 00_setup.md         # Installation & setup
├── 01_start.md         # First Django project
├── 02_templates...md   # Template configuration
├── 03_jinja2.md        # Jinja2 templating
├── 04_tailwind.md      # CSS framework
├── 05_admin_panel.md   # Admin panel basics (old - see 09)
├── 06_models.md        # ✅ Models & ORM (COMPREHENSIVE)
├── 07_relation_model.md # ✅ Relationships (COMPREHENSIVE)
├── 08_forms.md         # ✅ Forms & validation (COMPREHENSIVE)
├── 09_admin_panel.md   # ✅ Admin configuration (COMPREHENSIVE)
├── 10_orm_queries.md   # ✅ Database queries (COMPREHENSIVE)
```

---

## 🎯 Learning Path

### For Beginners
1. **Setup**: Read `00_setup.md` - Install Django and create project
2. **Basics**: Read `01_start.md` - Understand project structure
3. **Templates**: Read `02_templates.md` & `03_jinja2.md` - Learn templating
4. **Models**: Read `06_models.md` - Create database models
5. **Admin**: Read `09_admin_panel.md` - Manage data via admin

### For Intermediate
6. **Relationships**: Read `07_relation_model.md` - Create model relations
7. **Forms**: Read `08_forms.md` - Handle user input
8. **Queries**: Read `10_orm_queries.md` - Filter and search data
9. **Styling**: Read `04_tailwind.md` - Make it look good

### Study the Code
10. Look at `superLearning/ironman/models.py` - Review and Certificate models
11. Look at `superLearning/ironman/admin.py` - Complete admin setup
12. Look at `superLearning/ironman/forms.py` - ModelChoiceField & validation
13. Look at `superLearning/ironman/views.py` - Using forms, filters, is_valid()

---

## 🗄️ Database Models

### IronMan Model
```python
class IronMan(models.Model):
    name = CharField
    age = IntegerField with validators
    gender = CharField with choices
    hobby = CharField
    image = ImageField for uploads
    description = TextField
    phone = CharField
    created_at = DateTimeField auto_now_add
    updated_at = DateTimeField auto_now
```

### Review Model (One-to-Many)
```python
class Review(models.Model):
    ironman = ForeignKey(IronMan)  # One hero → Many reviews
    reviewer_name = CharField
    rating = IntegerField with choices
    comment = TextField
    is_approved = BooleanField
    created_at = DateTimeField
```

### Certificate Model (One-to-Many)
```python
class Certificate(models.Model):
    ironman = ForeignKey(IronMan)  # One hero → Many certificates
    certificate_type = CharField with choices
    title = CharField
    description = TextField
    issued_date = DateField
    issued_by = CharField
    certificate_number = CharField unique
    is_verified = BooleanField
    created_at = DateTimeField
```

---

## 📋 Forms & Validation

### ReviewForm
- Uses `ModelChoiceField` to select hero from database
- Custom validation for reviewer_name (min 2 chars)
- Custom validation for comment (min 10 chars)
- Uses `is_valid()` to validate before saving

### CertificateForm
- `ModelChoiceField` for hero selection
- Custom validation for unique certificate_number
- Custom validation for title (min 5 chars)

---

## 🎛️ Admin Panel Features

### IronManAdmin
- **list_display**: Show columns (name, age, gender, get_total_reviews, get_average_rating)
- **list_filter**: Filter by gender, age, hobby, created_at
- **search_fields**: Search by name, description, hobby
- **fieldsets**: Organize form fields in groups
- **readonly_fields**: Make created_at, updated_at read-only
- **inlines**: Show Reviews and Certificates inline (TabularInline)
- **filter_horizontal**: (None for this project, but can filter M2M)

### TabularInline (Reviews & Certificates)
```python
class ReviewTabularInline(admin.TabularInline):
    model = Review
    extra = 1
    fields = ['reviewer_name', 'rating', 'comment', 'is_approved']
    readonly_fields = ['created_at']

class CertificateTabularInline(admin.TabularInline):
    model = Certificate
    extra = 1
    fields = ['certificate_type', 'title', 'issued_date', 'issued_by', 'is_verified']
    readonly_fields = ['created_at']
```

### Registration
```python
admin.site.register(IronMan, IronManAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Certificate, CertificateAdmin)
```

---

## 🔍 Views & Filtering with objects.filter()

### Home View
- `IronMan.objects.all()` - Get all heroes
- Filter by name: `filter(name__icontains=name)`
- Filter by gender: `filter(gender=gender)`
- Filter by age range: `filter(age__gte=min_age, age__lte=max_age)`
- Filter by hobby: `filter(hobby__icontains=hobby)`

### Add Review View
- Get form with `ReviewForm()`
- Check form validity: `if form.is_valid()`
- Access cleaned data: `form.cleaned_data`
- Save: `form.save()`

### View Reviews
- Get approved reviews: `Review.objects.filter(is_approved=True)`
- Filter by hero: `filter(ironman_id=hero_id)`
- Filter by rating: `filter(rating__gte=min_rating)`

### View Certificates
- Get verified certificates: `Certificate.objects.filter(is_verified=True)`
- Filter by type: `filter(certificate_type=cert_type)`
- Filter by hero: `filter(ironman_id=hero_id)`

---

## 📝 ORM Query Examples

### Basic Queries
```python
# Get all
all_heroes = IronMan.objects.all()

# Get one
hero = IronMan.objects.get(id=1)

# Filter
male_heroes = IronMan.objects.filter(gender='M')
adults = IronMan.objects.filter(age__gte=18)

# Exclude
non_male = IronMan.objects.exclude(gender='M')

# Order
heroes = IronMan.objects.all().order_by('-age')

# Count
count = IronMan.objects.filter(gender='M').count()

# Check exists
exists = IronMan.objects.filter(age__gte=25).exists()
```

### Advanced Queries
```python
# Get related objects
hero = IronMan.objects.get(id=1)
reviews = hero.review_set.all()

# Filter related
reviews = Review.objects.filter(ironman__name__icontains='Iron')

# Optimize queries
reviews = Review.objects.select_related('ironman')
heroes = IronMan.objects.prefetch_related('review_set')

# Chain filters
heroes = IronMan.objects.filter(gender='M').filter(age__gte=25)

# Multiple conditions
heroes = IronMan.objects.filter(gender='M', age__gte=25)
```

---

## 🚀 Quick Start

### 1. Setup Database
```bash
cd superLearning
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 2. Run Development Server
```bash
python manage.py runserver
```

### 3. Access Admin Panel
- Go to: http://localhost:8000/admin/
- Login with superuser credentials
- Create heroes, reviews, and certificates

### 4. View Application
- Go to: http://localhost:8000/
- See all heroes with filtering
- Add reviews and certificates

---

## 📖 Notes Files Summary

| File | Topic | Key Concepts |
|------|-------|--------------|
| 06_models.md | Database Models | Field types, validators, Meta class, __str__(), image handling |
| 07_relation_model.md | Model Relationships | ForeignKey, OneToOneField, ManyToManyField, related_name, select_related |
| 08_forms.md | Django Forms | ModelForm, ModelChoiceField, is_valid(), cleaned_data, validation |
| 09_admin_panel.md | Admin Configuration | ModelAdmin, list_display, list_filter, fieldsets, TabularInline |
| 10_orm_queries.md | ORM Queries | filter(), exclude(), get(), lookups, Q objects, slicing, optimization |

---

## 💡 Key Learning Points

### Forms
✅ ModelChoiceField selects from database
✅ `is_valid()` validates form before saving
✅ `cleaned_data` contains validated input
✅ Custom `clean_*()` methods for field validation
✅ Always include `{% csrf_token %}` in forms

### Admin
✅ `list_display` shows which columns in list view
✅ `list_filter` adds filters on right side
✅ `TabularInline` displays related objects inline
✅ `filter_horizontal` for ManyToMany fields
✅ Custom methods with `short_description` for custom columns

### ORM
✅ `objects.all()` gets all records
✅ `objects.filter()` filters records
✅ `objects.get()` gets single record
✅ Lookups: `__gt`, `__gte`, `__icontains`, `__range`, etc.
✅ `select_related()` optimizes ForeignKey queries
✅ `prefetch_related()` optimizes ManyToMany queries

---

## 🔗 Related Files to Study

- **Code**: `superLearning/ironman/models.py`
- **Code**: `superLearning/ironman/forms.py`
- **Code**: `superLearning/ironman/admin.py`
- **Code**: `superLearning/ironman/views.py`
- **Docs**: All files in `Notes/` folder

---

## 📞 Common Questions

### Q: How to create new database table?
A: Define model in `models.py`, run `makemigrations`, then `migrate`

### Q: How to add data via admin?
A: Register model in `admin.py`, go to `/admin/`, create records

### Q: How to filter data in views?
A: Use `Model.objects.filter(condition)` with lookup operators

### Q: How to validate form input?
A: Use `form.is_valid()` and `form.cleaned_data` in views

### Q: How to show inline related objects in admin?
A: Use `TabularInline` or `StackedInline` and add to `inlines` list

---

## ✅ Learning Checklist

- [ ] Read all Notes files in order
- [ ] Study models.py - understand all 3 models
- [ ] Study forms.py - understand ModelChoiceField and validation
- [ ] Study admin.py - understand TabularInline and list_display
- [ ] Study views.py - understand form handling and filtering
- [ ] Create a superuser
- [ ] Access admin panel and create heroes
- [ ] Add reviews and certificates via admin
- [ ] Use filtering in admin (list_filter)
- [ ] Visit website and test hero filtering
- [ ] Try adding reviews/certificates via forms

---

**Happy Learning!** 🚀


