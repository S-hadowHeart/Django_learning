# Django Forms - Complete Guide

## What is a Form?

- **Form** = HTML form for user input
- Validates data before saving
- **ModelForm** = Form auto-generated from Django model
- Form validation = `is_valid()` method
- Cleaned data = `cleaned_data` attribute

---

## Form vs ModelForm

### Regular Form
```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
```

### ModelForm (From Model)
```python
from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['reviewer_name', 'rating', 'comment']
```

**Advantage**: ModelForm auto-creates fields from model

---

## ModelChoiceField

**Use**: Select a related object from database

```python
from django import forms
from .models import IronMan, Review

class ReviewForm(forms.ModelForm):
    # Select a hero from database
    ironman = forms.ModelChoiceField(
        queryset=IronMan.objects.all(),  # All heroes available
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Choose a Hero'
    )
    
    class Meta:
        model = Review
        fields = ['ironman', 'reviewer_name', 'rating', 'comment']
```

**Advanced - Filter Choices**:
```python
class ReviewForm(forms.ModelForm):
    # Only show heroes with age > 18
    ironman = forms.ModelChoiceField(
        queryset=IronMan.objects.filter(age__gte=18),
        label='Choose a Hero'
    )
    
    class Meta:
        model = Review
        fields = ['ironman', 'reviewer_name', 'rating', 'comment']
```

---

## Form Widgets (HTML Display)

```python
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['ironman', 'rating', 'comment']
        widgets = {
            'ironman': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select hero'
            }),
            'rating': forms.RadioSelect(),  # Radio buttons
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your review...'
            }),
        }
```

**Common Widgets**:
- `TextInput` - Single line text
- `Textarea` - Multi-line text
- `Select` - Dropdown
- `RadioSelect` - Radio buttons
- `CheckboxSelectMultiple` - Multiple checkboxes
- `DateInput` - Date picker
- `DateTimeInput` - Date & time
- `NumberInput` - Number input
- `EmailInput` - Email field
- `URLInput` - URL field

---

## Form Labels & Help Text

```python
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['reviewer_name', 'rating', 'comment']
        labels = {
            'reviewer_name': 'Your Full Name',
            'rating': 'How would you rate?',
            'comment': 'Your Review',
        }
        help_texts = {
            'reviewer_name': 'First and last name',
            'rating': 'Rate from 1 to 5',
            'comment': 'Minimum 10 characters',
        }
```

---

## Form Validation - is_valid()

## Basic Validation

```python
def add_review(request, hero_id):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        
        # Check if form is valid - MUST USE is_valid()
        if form.is_valid():
            form.save()
            return redirect('hero_list')
        else:
            # Form has errors - display them
            print(form.errors)
    else:
        form = ReviewForm()
    
    return render(request, 'form.html', {'form': form})
```

**In Template**:
```html
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Submit</button>
</form>

<!-- Display errors -->
{% if form.errors %}
    <div class="alert alert-danger">
        {% for field, errors in form.errors.items %}
            <p><strong>{{ field }}:</strong> {{ errors }}</p>
        {% endfor %}
    </div>
{% endif %}
```

---

## Custom Validation (clean_* methods)

```python
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['reviewer_name', 'rating', 'comment']
    
    # Validate single field
    def clean_reviewer_name(self):
        name = self.cleaned_data.get('reviewer_name')
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters')
        return name
    
    def clean_comment(self):
        comment = self.cleaned_data.get('comment')
        if len(comment) < 10:
            raise forms.ValidationError('Comment too short (min 10 chars)')
        return comment
    
    # Validate entire form (multiple fields)
    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('reviewer_name')
        rating = cleaned_data.get('rating')
        
        # Example: Prevent rating 1 with positive name
        if name and name.startswith('Test') and rating == 1:
            raise forms.ValidationError('Invalid combination!')
        
        return cleaned_data
```

---

## cleaned_data

**What**: Contains validated, cleaned form data

```python
def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        
        if form.is_valid():
            # Access cleaned data
            name = form.cleaned_data['reviewer_name']
            rating = form.cleaned_data['rating']
            comment = form.cleaned_data['comment']
            
            # Do something with data
            print(f"Review by {name}: {comment}")
            
            # Or save to model
            review = form.save()
    
    return render(request, 'form.html', {'form': form})
```

---

## Form Types

### 1. Django Forms
```python
from django import forms

class SimpleForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
```

### 2. ModelForms
```python
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['ironman', 'rating', 'comment']
```

### 3. Filter Forms (Not saving to model)
```python
class FilterForm(forms.Form):
    name = forms.CharField(required=False)
    gender = forms.ChoiceField(required=False)
    min_age = forms.IntegerField(required=False)
```

---

## Form Display Options

### Option 1: Manual HTML
```html
<form method="POST">
    {% csrf_token %}
    <label>Name: {{ form.name }}</label>
    <label>Rating: {{ form.rating }}</label>
    <button type="submit">Submit</button>
</form>
```

### Option 2: Auto Rendering
```html
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}       <!-- As paragraphs -->
    {{ form.as_table }}   <!-- As table -->
    {{ form.as_ul }}      <!-- As list -->
    <button type="submit">Submit</button>
</form>
```

### Option 3: Bootstrap Styling
```html
<form method="POST">
    {% csrf_token %}
    {% for field in form %}
        <div class="mb-3">
            <label class="form-label">{{ field.label }}</label>
            {{ field|add_class:"form-control" }}
            {% if field.errors %}
                <div class="invalid-feedback">
                    {{ field.errors }}
                </div>
            {% endif %}
        </div>
    {% endfor %}
    <button class="btn btn-primary">Submit</button>
</form>
```

---

## Common Form Validation Errors

```python
# Field required
if not form.cleaned_data.get('name'):
    raise forms.ValidationError('Name is required')

# Invalid email
email = form.cleaned_data.get('email')
if '@' not in email:
    raise forms.ValidationError('Invalid email')

# Duplicate check
if User.objects.filter(email=email).exists():
    raise forms.ValidationError('Email already registered')

# Value in choices
if value not in [choice[0] for choice in CHOICES]:
    raise forms.ValidationError('Invalid choice')
```

---

## Summary

✅ Use ModelForm to auto-generate from model
✅ Use ModelChoiceField for database selections
✅ Use `is_valid()` to validate before saving
✅ Access validated data with `cleaned_data`
✅ Use `clean_*()` methods for custom validation
✅ Use widgets to customize HTML rendering
✅ Always include `{% csrf_token %}` in forms
✅ Display errors to user in template
