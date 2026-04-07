# Django Admin Panel - Getting Started Guide

## What is Django Admin?

- **Admin Panel** = Built-in web interface to manage database
- Auto-generated from your models
- Requires zero frontend code
- Perfect for data management without building UI
- Located at `/admin/`

### Why Use Admin?

✅ Built-in CRUD (Create, Read, Update, Delete)
✅ No need to build manage pages
✅ User authentication built-in
✅ Powerful searching and filtering
✅ Handles relationships automatically
✅ Production-ready security

---

## Step 1: Create a Superuser

Before accessing admin, create an admin account:

```bash
python manage.py createsuperuser
```

**Enter information:**
- **Username**: admin (or your choice)
- **Email**: your@email.com
- **Password**: strong password (8+ chars)
- **Confirm password**: repeat password

**Output:**
```
Superuser created successfully.
```

---

## Step 2: Run Development Server

```bash
python manage.py runserver
```

**Console shows:**
```
Starting development server at http://127.0.0.1:8000/
```

---

## Step 3: Access Admin Panel

### Visit Admin URL
```
http://localhost:8000/admin/
```

### Login
- Username: Your superuser username
- Password: Your superuser password

### You see:
- Django admin dashboard
- List of apps
- "Users" and "Groups" models from Django

---

## Step 4: Register Your Models

To manage your models in admin, register them:

**File**: `ironman/admin.py`

```python
from django.contrib import admin
from .models import IronMan

# Basic registration
admin.site.register(IronMan)
```

Now visit admin and you'll see "IronMan" in the list!

---

## Basic Admin Features

### 1. Add New Record

Click "Add" button → Fill form → Click "Save"

### 2. Edit Record

Click on record → Edit fields → Click "Save"

### 3. Delete Record

Select record → Choose "Delete selected" action → Confirm

### 4. Search

Click model name → Use search box to find records

### 5. Filter

Click model name → Use filter options on right side

---

## Improve Model Display in Admin

### The __str__ Method

Without `__str__`, record shows as "IronMan object (1)"

**Add to your model:**

```python
class IronMan(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    
    def __str__(self):
        return self.name  # Shows name instead of "object (1)"
```

Now admin shows: "Tony", "Steve", "Bruce" etc.

---

## Basic Admin Customization

### Display Specific Fields

```python
from django.contrib import admin
from .models import IronMan

class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']  # Show these columns

admin.site.register(IronMan, IronManAdmin)
```

**Before**: Lists all fields
**After**: Lists only name, age, gender

### Add Search

```python
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']
    search_fields = ['name', 'description']  # Searchable fields

admin.site.register(IronMan, IronManAdmin)
```

Now search box appears - search by name or description

### Add Filters

```python
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']
    search_fields = ['name']
    list_filter = ['gender', 'age']  # Filter options on right

admin.site.register(IronMan, IronManAdmin)
```

Now you can filter by gender or age

### Combine All

```python
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']
    search_fields = ['name', 'hobby']
    list_filter = ['gender', 'created_at']
    ordering = ['-created_at']  # Newest first

admin.site.register(IronMan, IronManAdmin)
```

---

## Quick Admin Setup Template

Copy this for any model:

```python
from django.contrib import admin
from .models import Hero, Review

class HeroAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'status']
    search_fields = ['name', 'description']
    list_filter = ['status', 'created_at']
    ordering = ['-created_at']

admin.site.register(Hero, HeroAdmin)
admin.site.register(Review)  # Or use basic registration
```

---

## What Happens After Migration?

After `python manage.py migrate`, Django creates default models:

### Available in Admin

- **Users** - User accounts for login
- **Groups** - Organize user permissions
- **Your models** - After you register them

### User Management

- Create/edit user accounts
- Set permissions
- Manage staff status
- Password resets

---

## Admin Common Tasks

### Create Test Data

1. Visit `/admin/`
2. Click "Add" for your model
3. Fill form
4. Click "Save"

### Edit Existing Data

1. Visit `/admin/`
2. Click model name
3. Click record to edit
4. Edit fields
5. Click "Save"

### Delete Data

1. Visit `/admin/`
2. Click model name
3. Check boxes for records to delete
4. Select action "Delete selected"
5. Click "Go"
6. Confirm deletion

### Filter Data

1. Visit `/admin/`
2. Click model name
3. Click filter option on right
4. Records are filtered

### Search Data

1. Visit `/admin/`
2. Click model name
3. Type in search box
4. Results appear instantly

---

## Multiple Models Example

```python
# admin.py
from django.contrib import admin
from .models import IronMan, Review, Certificate

# IronMan Admin
@admin.register(IronMan)
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']
    search_fields = ['name']
    list_filter = ['gender']

# Review Admin
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer_name', 'rating', 'ironman']
    list_filter = ['rating', 'created_at']

# Certificate Admin
@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['title', 'ironman', 'issued_date']
    list_filter = ['certificate_type', 'issued_date']
```

---

## Understanding Admin Options

| Option | Purpose | Example |
|--------|---------|---------|
| `list_display` | Columns shown in list | `['name', 'age']` |
| `search_fields` | Text search fields | `['name', 'email']` |
| `list_filter` | Filter sidebar | `['status', 'gender']` |
| `ordering` | Default sort | `['-created_at']` |
| `readonly_fields` | Can't edit | `['created_at']` |
| `fieldsets` | Organize edit form | See note 09 |

---

## Admin Permissions

Default permissions Django creates:

- **View** - See records
- **Add** - Create new records
- **Change** - Edit records
- **Delete** - Remove records

### User Types

- **Superuser** - Full access (all permissions)
- **Staff** - Can access admin panel (depends on permissions)
- **Regular user** - No admin access

---

## Customizing Admin Site Header

```python
# admin.py
from django.contrib import admin

admin.site.site_header = "Hero Management"
admin.site.site_title = "Admin"
admin.site.index_title = "Welcome to Admin"
```

---

## Common Problems & Solutions

### Can't Login to Admin

**Problem**: "Username/password incorrect"
**Solution**: 
- Make sure superuser was created: `python manage.py createsuperuser`
- Check caps lock
- Reset password: `python manage.py changepassword username`

### Model Not Showing in Admin

**Problem**: Created model but doesn't appear in admin
**Solution**:
- Register in `admin.py`: `admin.site.register(Model)`
- Check model is in an INSTALLED_APP
- Restart Django server

### Can't Edit a Field

**Problem**: Field shows but won't edit
**Solution**:
- Check if field is in `readonly_fields`
- Check database permissions
- Try different user

### Filter Not Working

**Problem**: Filter sidebar appears but doesn't filter
**Solution**:
- Check filter field exists in model
- Verify field name spelling
- Make sure model has data

### Search Not Working

**Problem**: Search box doesn't find records
**Solution**:
- Check field is in `search_fields`
- Make sure model has data
- Check field contains searchable text

---

## Next: Advanced Admin (Note 09)

For more advanced features:
- **TabularInline** - Edit related objects inline
- **Custom actions** - Bulk operations
- **Custom filters** - Advanced filtering
- **Custom forms** - Better form handling
- **Permissions** - Control who sees what

---

## Summary

✅ Create superuser: `python manage.py createsuperuser`
✅ Register model: `admin.site.register(Model)`
✅ Add __str__ method for better display
✅ Use list_display to customize columns
✅ Use search_fields for text search
✅ Use list_filter for filtering
✅ Use readonly_fields for display-only data
✅ Organize with fieldsets (advanced)
✅ Test with sample data
✅ Users and Groups built-in

---

## Learning Path

1. ✅ **Create superuser** and login
2. ✅ **Register models** in admin
3. ✅ **Add data** through admin
4. ✅ **Test search & filter**
5. ✅ **Customize display** (list_display)
6. Read note **09_admin_panel.md** for advanced features

---

## Quick Command Reference

```bash
# Create admin user
python manage.py createsuperuser

# Change password
python manage.py changepassword username

# List users
python manage.py dumpdata auth.user

# Delete all data (careful!)
python manage.py flush

# Run server
python manage.py runserver
```

---

**You now have everything needed to start using Django admin! Start creating your superuser and adding data. 🎉**

Next: Read **09_admin_panel.md** for advanced admin customization
