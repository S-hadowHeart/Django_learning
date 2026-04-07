from django.contrib import admin
from .models import IronMan, Review, Certificate


# TabularInline for Review - Display reviews in a table format within IronMan
class ReviewTabularInline(admin.TabularInline):
    model = Review
    extra = 1  # Shows 1 empty form for adding new review
    fields = ['reviewer_name', 'rating', 'comment', 'is_approved']
    readonly_fields = ['created_at']


# TabularInline for Certificate - Display certificates in a table format within IronMan
class CertificateTabularInline(admin.TabularInline):
    model = Certificate
    extra = 1  # Shows 1 empty form for adding new certificate
    fields = ['certificate_type', 'title', 'issued_date', 'issued_by', 'is_verified']
    readonly_fields = ['created_at']


# IronMan ModelAdmin - Main admin configuration
class IronManAdmin(admin.ModelAdmin):
    # Display columns in list view
    list_display = ['name', 'age', 'gender', 'hobby', 'get_total_reviews', 'get_average_rating']
    
    # Add filters on the right side
    list_filter = ['gender', 'age', 'created_at', 'hobby']
    
    # Search functionality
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
            'classes': ('collapse',)  # Collapse this section by default
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
    
    # Add inline views for related Reviews and Certificates
    inlines = [ReviewTabularInline, CertificateTabularInline]
    
    # Make reviews and certificates editable horizontally
    filter_horizontal = []
    
    # Custom actions
    actions = ['approve_hero']
    
    def approve_hero(self, request, queryset):
        count = queryset.count()
        self.message_user(request, f"Approved {count} hero(es)")
    approve_hero.short_description = "Mark selected heroes as approved"


# Review ModelAdmin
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


# Certificate ModelAdmin
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['certificate_number', 'title', 'ironman', 'certificate_type', 'issued_date', 'is_verified']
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


# Register models
admin.site.register(IronMan, IronManAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Certificate, CertificateAdmin)
