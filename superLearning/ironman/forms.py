from django import forms
from .models import IronMan, Review, Certificate


# Review Form with ModelChoiceField
class ReviewForm(forms.ModelForm):
    # ModelChoiceField to select an IronMan from database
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
            'rating': forms.Select(attrs={
                'class': 'form-control'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your review here...'
            }),
        }
        labels = {
            'reviewer_name': 'Your Name',
            'rating': 'Rating',
            'comment': 'Your Review',
        }
    
    # Custom validation
    def clean_reviewer_name(self):
        name = self.cleaned_data.get('reviewer_name')
        if len(name) < 2:
            raise forms.ValidationError('Name must be at least 2 characters long')
        return name
    
    def clean_comment(self):
        comment = self.cleaned_data.get('comment')
        if len(comment) < 10:
            raise forms.ValidationError('Comment must be at least 10 characters long')
        return comment


# Certificate Form with ModelChoiceField
class CertificateForm(forms.ModelForm):
    # ModelChoiceField to select an IronMan
    ironman = forms.ModelChoiceField(
        queryset=IronMan.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-control'
        }),
        label='Award Certificate to Hero'
    )
    
    class Meta:
        model = Certificate
        fields = ['ironman', 'certificate_type', 'title', 'description', 'issued_date', 'issued_by', 'certificate_number']
        widgets = {
            'certificate_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Certificate Title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description of the certificate'
            }),
            'issued_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'issued_by': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Issued by (Organization/Person)'
            }),
            'certificate_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Unique Certificate Number'
            }),
        }
    
    # Custom validation
    def clean_certificate_number(self):
        cert_num = self.cleaned_data.get('certificate_number')
        # Check if certificate number already exists
        if Certificate.objects.filter(certificate_number=cert_num).exists():
            raise forms.ValidationError('This certificate number already exists!')
        return cert_num
    
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError('Title must be at least 5 characters long')
        return title


# IronMan Filter Form (for filtering heroes)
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
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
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
    
    hobby = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by hobby...'
        })
    )
