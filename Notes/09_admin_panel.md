# Django Admin Panel - Complete Guide

## What is Django Admin?

- **Admin Panel** = Built-in interface to manage database
- Located at `/admin/`
- Create, read, update, delete data (CRUD)
- Auto-generated from models
- No extra code needed (just register models)

---

## Registering Models

### Basic Registration
```python
# admin.py
from django.contrib import admin
from .models import IronMan

admin.site.register(IronMan)
```

### With Custom Configuration
```python
from django.contrib import admin
from .models import IronMan

class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender']

admin.site.register(IronMan, IronManAdmin)
```

---

## ModelAdmin Configuration

### 1. list_display - Show columns in list view
```python
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'gender', 'hobby']
```

**Show method results**:
```python
class IronManAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'get_hero_status']
    
    def get_hero_status(self, obj):
        return f"{obj.name} - Age {obj.age}"
    get_hero_status.short_description = 'Hero Status'
```

---

### 2. list_filter - Add filters on right side
```python
class IronManAdmin(admin.ModelAdmin):
    list_filter = ['gender', 'age', 'hobby', 'created_at']
```

**Custom filter**:
```python
from django.contrib.admin import SimpleListFilter

class AgeGroupFilter(SimpleListFilter):
    title = 'Age Group'
    parameter_name = 'age_group'
    
    def lookups(self, request, model_admin):
        return (
            ('young', 'Under 30'),
            ('middle', '30-60'),
            ('old', 'Over 60'),
        )
    
    def queryset(self, request, queryset):
        if self.value() == 'young':
            return queryset.filter(age__lt=30)
        if self.value() == 'middle':
            return queryset.filter(age__gte=30, age__lte=60)
        if self.value() == 'old':
            return queryset.filter(age__gt=60)

class IronManAdmin(admin.ModelAdmin):
    list_filter = [AgeGroupFilter, 'gender']
```

---

### 3. search_fields - Add search box
```python
class IronManAdmin(admin.ModelAdmin):
    search_fields = ['name', 'description', 'hobby']
    # Can search by these fields
```

---

### 4. fieldsets - Organize detail view
```python
class IronManAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'age', 'gender', 'phone')
        }),
        ('Details', {
            'fields': ('hobby', 'description')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Advanced', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Collapsed by default
        }),
    )
```

---

### 5. readonly_fields - Read-only data
```python
class IronManAdmin(admin.ModelAdmin):
    readonly_fields = ['created_at', 'updated_at', 'get_review_count']
    
    def get_review_count(self, obj):
        return obj.review_set.count()
    get_review_count.short_description = 'Total Reviews'
```

---

### 6. filter_horizontal - Many-to-Many display
```python
from .models import IronMan, Power

class IronManAdmin(admin.ModelAdmin):
    filter_horizontal = ['powers']  # Horizontal selection widget for M2M

admin.site.register(IronMan, IronManAdmin)
```

**Alternative: `filter_vertical`**
```python
class IronManAdmin(admin.ModelAdmin):
    filter_vertical = ['powers']  # Vertical selection (less common)
```

---

## TabularInline - Edit related objects inline

```python
from django.contrib import admin
from .models import IronMan, Review, Certificate

# Display reviews inside hero edit page
class ReviewTabularInline(admin.TabularInline):
    model = Review
    extra = 1  # Show 1 empty form for new review
    fields = ['reviewer_name', 'rating', 'comment', 'is_approved']
    readonly_fields = ['created_at']

# Display certificates inside hero edit page
class CertificateTabularInline(admin.TabularInline):
    model = Certificate
    extra = 1
    fields = ['title', 'certificate_type', 'issued_date', 'is_verified']

class IronManAdmin(admin.ModelAdmin):
    inlines = [ReviewTabularInline, CertificateTabularInline]

admin.site.register(IronMan, IronManAdmin)
```

---

## StackedInline - Alternative to TabularInline

```python
class ReviewStackedInline(admin.StackedInline):
    model = Review
    extra = 1  # Show 1 empty form
    fields = ['reviewer_name', 'rating', 'comment', 'is_approved']

class IronManAdmin(admin.ModelAdmin):
    inlines = [ReviewStackedInline]
```

**Difference**:
- `TabularInline` = Table format (more compact)
- `StackedInline` = Stacked format (easier to read)

---

## Custom Actions

```python
class IronManAdmin(admin.ModelAdmin):
    actions = ['make_approved', 'export_csv']
    
    def make_approved(self, request, queryset):
        count = queryset.update(approved=True)
        self.message_user(request, f'{count} heroes approved')
    make_approved.short_description = 'Approve selected heroes'
    
    def export_csv(self, request, queryset):
        import csv
        response = HttpResponse(content_type='text/csv')
        writer = csv.writer(response)
        writer.writerow(['Name', 'Age', 'Gender'])
        for hero in queryset:
            writer.writerow([hero.name, hero.age, hero.gender])
        return response
    export_csv.short_description = 'Export to CSV'

admin.site.register(IronMan, IronManAdmin)
```

---

## Complete Admin Example

```python
from django.contrib import admin
from .models import IronMan, Review, Certificate

# Inline for Review
class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1
    fields = ['reviewer_name', 'rating', 'is_approved']

# Inline for Certificate
class CertificateInline(admin.TabularInline):
    model = Certificate
    extra = 1
    fields = ['title', 'certificate_type', 'is_verified']

# IronMan Admin
class IronManAdmin(admin.ModelAdmin):
    # List view
    list_display = ['name', 'age', 'gender', 'get_total_reviews']
    list_filter = ['gender', 'age', 'created_at']
    search_fields = ['name', 'description', 'hobby']
    
    # Detail view
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'age', 'gender', 'phone')
        }),
        ('Details', {
            'fields': ('hobby', 'description', 'image')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
    
    # Related objects
    inlines = [ReviewInline, CertificateInline]
    
    filter_horizontal = []
    
    # Custom method
    def get_total_reviews(self, obj):
        return obj.review_set.count()
    get_total_reviews.short_description = 'Reviews'

# Register
admin.site.register(IronMan, IronManAdmin)
admin.site.register(Review)
admin.site.register(Certificate)
```

---

## Admin Site Customization

```python
# admin.py
from django.contrib import admin

admin.site.site_header = "Hero Management Panel"
admin.site.site_title = "Heroes Admin"
admin.site.index_title = "Welcome to Admin Panel"
```

---

## Permission System

```python
class IronManAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Only staff can add
        return request.user.is_staff
    
    def has_change_permission(self, request, obj=None):
        # Only superuser can edit
        return request.user.is_superuser
    
    def has_delete_permission(self, request, obj=None):
        # Only superuser can delete
        return request.user.is_superuser
```

---

## Creating Superuser

```bash
python manage.py createsuperuser
# Enter username, email, password
```

Then login at: `http://localhost:8000/admin/`

---

## Summary

✅ Register models with `admin.site.register()`
✅ Use `list_display` to show columns
✅ Use `list_filter` to add filters
✅ Use `search_fields` for search
✅ Use `fieldsets` to organize detail view
✅ Use `TabularInline` for related objects
✅ Use `filter_horizontal` for M2M fields
✅ Create custom actions for bulk operations
✅ Set permissions properly
✅ Customize site header/title
