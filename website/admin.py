from django.contrib import admin
from .models import Program

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('name', 'degree_type', 'faculty', 'tuition_display', 'duration', 'is_active', 'order')
    list_filter = ('degree_type', 'faculty', 'is_active')
    search_fields = ('name', 'description')
    list_editable = ('order', 'is_active')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'degree_type', 'faculty', 'description')
        }),
        ('Program Details', {
            'fields': ('duration', 'tuition_fee', 'order', 'is_active')
        }),
        ('Subject Configuration', {
            'fields': ('subject1_label', 'subject2_label', 'subject1_options', 'subject2_options'),
            'description': 'Configure the subjects that applicants need to select for this program',
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )