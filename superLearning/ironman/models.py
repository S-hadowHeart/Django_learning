from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# IronMan Model - Hero Information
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
        return self.review_set.count()

    def get_average_rating(self):
        reviews = self.review_set.all()
        if reviews.exists():
            total = sum(r.rating for r in reviews)
            return round(total / reviews.count(), 2)
        return 0


# Review Model - One-to-Many relationship with IronMan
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


# Certificate Model - One-to-Many relationship with IronMan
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