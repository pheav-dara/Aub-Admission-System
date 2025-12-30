from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    # Display columns in list view
    list_display = (
        'application_id', 
        'full_name_en', 
        'program', 
        'degree', 
        'status', 
        'payment_status', 
        'created_at'
    )
    
    # Filters in the right sidebar
    list_filter = (
        'status', 
        'degree', 
        'payment_status', 
        'created_at'
    )
    
    # Search fields
    search_fields = (
        'application_id', 
        'first_name_en', 
        'last_name_en', 
        'first_name_kh', 
        'last_name_kh', 
        'phone_number'
    )
    
    # Read-only fields
    readonly_fields = (
        'application_id', 
        'created_at', 
        'updated_at', 
        'submitted_at'
    )
    
    # Items per page
    list_per_page = 20
    
    # Field organization in edit view
    fieldsets = (
        ('Application Information', {
            'fields': (
                'application_id', 
                'status', 
                'notes', 
                'created_at', 
                'updated_at', 
                'submitted_at'
            )
        }),
        ('Register Information', {
            'fields': (
                'degree', 
                'program', 
                'shift', 
                'subject1_grade', 
                'subject2_grade'
            )
        }),
        ('Student Information', {
            'fields': (
                'first_name_kh', 'last_name_kh',
                'first_name_en', 'last_name_en',
                'sex', 'date_of_birth', 'nationality',
                'telegram', 'father_name', 'mother_name'
            )
        }),
        ('Current Address', {
            'fields': (
                'current_country', 
                'current_province', 
                'current_district', 
                'current_commune', 
                'current_village'
            )
        }),
        ('Permanent Address', {
            'fields': (
                'permanent_country', 
                'permanent_province', 
                'permanent_district', 
                'permanent_commune', 
                'permanent_village'
            )
        }),
        ('Education Information', {
            'fields': (
                'education_level', 'grade', 'exam_year',
                'bac_cert_code', 'high_school_name', 'high_school_location',
                'career_type', 'organization', 'apply_scholarship', 'scholarship_approved'
            )
        }),
        ('Contact Information', {
            'fields': (
                'phone_number', 'guardian_number',
                'emergency_name', 'emergency_relationship',
                'emergency_phone', 'emergency_workplace'
            )
        }),
        ('Payment Information', {
            'fields': (
                'payment_method', 
                'payment_status', 
                'payment_amount'
            )
        }),
        ('Documents', {
            'fields': (
                'id_front', 'id_back', 
                'high_school_cert', 'family_book', 
                'photo_4x6', 'computer_cert'
            ),
            'classes': ('collapse',)  # Collapsible section
        }),
        ('Terms Agreement', {
            'fields': ('terms_agreed',),
            'classes': ('collapse',)
        }),
    )
    
    # Admin actions
    actions = [
        'mark_as_approved', 
        'mark_as_rejected', 
        'mark_payment_completed'
    ]
    
    def mark_as_approved(self, request, queryset):
        count = queryset.update(status='approved')
        self.message_user(request, f'{count} application(s) marked as approved.')
    mark_as_approved.short_description = "Mark selected as Approved"
    
    def mark_as_rejected(self, request, queryset):
        count = queryset.update(status='rejected')
        self.message_user(request, f'{count} application(s) marked as rejected.')
    mark_as_rejected.short_description = "Mark selected as Rejected"
    
    def mark_payment_completed(self, request, queryset):
        count = queryset.update(payment_status=True)
        self.message_user(request, f'{count} application(s) marked as payment completed.')
    mark_payment_completed.short_description = "Mark payment as completed"