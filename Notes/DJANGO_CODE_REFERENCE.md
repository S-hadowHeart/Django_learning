# Django Code Reference - Models, Forms, Admin

## Complete Ironman App Code Examples

---

## 📦 Models (ironman/models.py)

### IronMan Model with Validators
```python
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class IronMan(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('NP', 'Prefer not to say')
    ]
    
    name = models.CharField(max_length=100)
    age = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(120)])
    hobby = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images')
    description = models.TextField(default='no description')
    phone = models.CharField(max_length=10, default='no phone')
    gender = models.CharField(max_length=2, choices=GENDER_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Iron Mans"

    def __str__(self):
        return self.name

    def get_total_reviews(self):
        """Count total reviews"""
        return self.review_set.count()

    def get_average_rating(self):
        """Calculate average rating"""
        reviews = self.review_set.all()
        if reviews.exists():
            total = sum(r.rating for r in reviews)
            return round(total / reviews.count(), 2)
        return 0
```

### Review Model - One-to-Many Relationship
```python
class Review(models.Model):
    RATING_CHOICES = [
        (1, '⭐ Poor'),
        (2, '⭐⭐ Fair'),
        (3, '⭐⭐⭐ Good'),
        (4, '⭐⭐⭐⭐ Very Good'),
        (5, '⭐⭐⭐⭐⭐ Excellent')
    ]
    
    ironman = models.ForeignKey(IronMan, on_delete=models.CASCADE)
    reviewer_name = models.CharField(max_length=100)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Review by {self.reviewer_name} for {self.ironman.name}"
```

### Certificate Model - One-to-Many Relationship
```python
class Certificate(models.Model):
    CERTIFICATE_TYPE_CHOICES = [
        ('TRAINING', 'Training Certificate'),
        ('ACHIEVEMENT', 'Achievement Certificate'),
        ('SPECIAL', 'Special Recognition'),
        ('COMPLETION', 'Course Completion')
    ]
    
    ironman = models.ForeignKey(IronMan, on_delete=models.CASCADE)
    certificate_type = models.CharField(max_length=20, choices=CERTIFICATE_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    issued_date = models.DateField()
    issued_by = models.CharField(max_length=100)
    certificate_number = models.CharField(max_length=50, unique=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-issued_date']

    def __str__(self):
        return f"{self.title} - {self.ironman.name}"
```

---

## 📝 Forms (ironman/forms.py)

### ReviewForm with ModelChoiceField
```python
from django import forms
from .models import IronMan, Review

class ReviewForm(forms.ModelForm):
    # ModelChoiceField - Select hero from database
    ironman = forms.ModelChoiceField(
        queryset=IronMan.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-control',
            'placeholder': 'Select a Hero'
        }),
        label='Select Hero to Review'
    )
    
    class Meta:
        model = Review
        fields = ['ironman', 'reviewer_name', 'rating', 'comment']
        widgets = {
            'reviewer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your name'
            }),
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your review here...'
            }),
        }
    
    # Custom field validation
    def clean_reviewer_name(self):
        name = self.cleaned_data.get('reviewer_name')
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters long')
        return name
    
    # Custom validation for another field
    def clean_comment(self):
        comment = self.cleaned_data.get('comment')
        if len(comment) < 10:
            raise forms.ValidationError('Comment must be at least 10 characters long')
        return comment
```

### CertificateForm with Unique Validation
```python
class CertificateForm(forms.ModelForm):
    ironman = forms.ModelChoiceField(
        queryset=IronMan.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Award Certificate to Hero'
    )
    
    class Meta:
        model = Certificate
        fields = ['ironman', 'certificate_type', 'title', 'description', 
                 'issued_date', 'issued_by', 'certificate_number']
        widgets = {
            'certificate_type': forms.Select(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'issued_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'issued_by': forms.TextInput(attrs={'class': 'form-control'}),
            'certificate_number': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    # Check if certificate number already exists
    def clean_certificate_number(self):
        cert_num = self.cleaned_data.get('certificate_number')
        if Certificate.objects.filter(certificate_number=cert_num).exists():
            raise forms.ValidationError('This certificate number already exists!')
        return cert_num

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError('Title must be at least 5 characters long')
        return title
```

### Filter Form (Not saving to model)
```python
class IronManFilterForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by name...'
        })
    )
    
    gender = forms.ChoiceField(
        required=False,
        choices=[('', 'All Genders')] + list(IronMan._meta.get_field('gender').choices),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    min_age = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Min Age'
        })
    )
    
    max_age = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Max Age'
        })
    )
```

---

## 🎛️ Admin Configuration (ironman/admin.py)

### TabularInline for Reviews
```python
from django.contrib import admin
from .models import IronMan, Review, Certificate

class ReviewTabularInline(admin.TabularInline):
    model = Review
    extra = 1  # Show 1 empty form
    fields = ['reviewer_name', 'rating', 'comment', 'is_approved']
    readonly_fields = ['created_at']
```

### TabularInline for Certificates
```python
class CertificateTabularInline(admin.TabularInline):
    model = Certificate
    extra = 1  # Show 1 empty form
    fields = ['certificate_type', 'title', 'issued_date', 'issued_by', 'is_verified']
    readonly_fields = ['created_at']
```

### IronManAdmin with list_display, inlines, filter_horizontal
```python
class IronManAdmin(admin.ModelAdmin):
    # Show these columns in list view
    list_display = ['name', 'age', 'gender', 'hobby', 'get_total_reviews', 'get_average_rating']
    
    # Add filters on the right side
    list_filter = ['gender', 'age', 'created_at', 'hobby']
    
    # Add search functionality
    search_fields = ['name', 'description', 'hobby']
    
    # Organize fields in detail view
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
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Collapsed by default
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
    
    # Show related Reviews and Certificates inline
    inlines = [ReviewTabularInline, CertificateTabularInline]
    
    # For ManyToMany fields (filter_horizontal or filter_vertical)
    filter_horizontal = []
```

### ReviewAdmin
```python
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer_name', 'ironman', 'rating', 'is_approved', 'created_at']
    list_filter = ['rating', 'is_approved', 'created_at']
    search_fields = ['reviewer_name', 'comment', 'ironman__name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Review Information', {
            'fields': ('ironman', 'reviewer_name', 'rating', 'comment')
        }),
        ('Status', {
            'fields': ('is_approved',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
```

### CertificateAdmin
```python
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['certificate_number', 'title', 'ironman', 'certificate_type', 
                    'issued_date', 'is_verified']
    list_filter = ['certificate_type', 'is_verified', 'issued_date']
    search_fields = ['title', 'certificate_number', 'ironman__name', 'issued_by']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Certificate Details', {
            'fields': ('ironman', 'title', 'certificate_type', 'certificate_number')
        }),
        ('Issuing Information', {
            'fields': ('issued_by', 'issued_date', 'description')
        }),
        ('Verification', {
            'fields': ('is_verified',)
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
```

### Registration with admin.site.register
```python
admin.site.register(IronMan, IronManAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Certificate, CertificateAdmin)
```

---

## 🔍 Views with Forms & Filtering (ironman/views.py)

### Add Review View with is_valid()
```python
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import IronMan, Review
from .forms import ReviewForm

def add_review(request, hero_id):
    hero = get_object_or_404(IronMan, id=hero_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        
        # Check if form data is valid - is_valid()
        if form.is_valid():
            review = form.save(commit=False)
            review.ironman = hero
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('contact_hero', hero_id=hero_id)
        else:
            # Display errors if not valid
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ReviewForm(initial={'ironman': hero})
    
    return render(request, 'ironman/add_review.html', {'form': form, 'hero': hero})
```

### Filter Heroes with objects.filter()
```python
def home(request):
    # Get all heroes - objects.all()
    heros = IronMan.objects.all()
    
    # Filter form
    form = IronManFilterForm(request.GET)
    
    # Apply filters using objects.filter()
    if form.is_valid():
        name = form.cleaned_data.get('name')
        gender = form.cleaned_data.get('gender')
        min_age = form.cleaned_data.get('min_age')
        max_age = form.cleaned_data.get('max_age')
        
        # Filter by name (case-insensitive contains)
        if name:
            heros = heros.filter(name__icontains=name)
        
        # Filter by gender (exact match)
        if gender:
            heros = heros.filter(gender=gender)
        
        # Filter by age range
        if min_age:
            heros = heros.filter(age__gte=min_age)
        if max_age:
            heros = heros.filter(age__lte=max_age)
    
    return render(request, 'iron_index.html', {'heros': heros, 'form': form})
```

### View Reviews with Filter
```python
def view_reviews(request):
    # Get all approved reviews - objects.filter()
    reviews = Review.objects.filter(is_approved=True).select_related('ironman')
    
    # Filter by hero if specified
    hero_id = request.GET.get('hero_id')
    if hero_id:
        reviews = reviews.filter(ironman_id=hero_id)
    
    # Filter by minimum rating
    min_rating = request.GET.get('min_rating')
    if min_rating:
        reviews = reviews.filter(rating__gte=min_rating)
    
    return render(request, 'ironman/view_reviews.html', {'reviews': reviews})
```

---

## 📋 Summary: Key Concepts Used

### Models
✅ ForeignKey for one-to-many relationships
✅ Choices field for predefined options
✅ DateTimeField with auto_now, auto_now_add
✅ Custom methods for calculations
✅ Meta class for ordering and display names

### Forms
✅ ModelForm auto-generated from model
✅ ModelChoiceField for database selections
✅ Custom clean_* methods for validation
✅ Widgets for custom HTML rendering
✅ is_valid() before saving data

### Admin
✅ list_display to show columns
✅ list_filter to add filters
✅ TabularInline to show related objects
✅ fieldsets to organize fields
✅ readonly_fields for display-only fields
✅ admin.site.register() to register models

### Views
✅ objects.all() to get all records
✅ objects.filter() with lookup operators
✅ form.is_valid() to validate user input
✅ form.cleaned_data to access validated data
✅ form.errors to display validation errors
✅ form.save() to save to database

---

All code is ready to use! Study these examples to master Django. 🚀
