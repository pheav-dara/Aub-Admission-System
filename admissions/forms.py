# forms.py - UPDATED
from django import forms
from .models import Application
from django.core.validators import FileExtensionValidator

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = '__all__'
        exclude = [
            'application_id', 'status', 'notes', 
            'created_at', 'updated_at', 'submitted_at',
            'payment_status', 'scholarship_approved'
        ]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Make program field not required in form since we'll set it programmatically
        self.fields['program'].required = False
        
        # Make payment_amount not required (we'll set it to default value)
        self.fields['payment_amount'].required = False
        
        # Date field
        self.fields['date_of_birth'].widget = forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
        
        # Number fields
        self.fields['exam_year'].widget = forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g., 2024'
        })
        
        # Phone fields
        phone_attrs = {'class': 'form-control', 'placeholder': 'e.g., 012 345 678'}
        self.fields['phone_number'].widget = forms.TextInput(attrs=phone_attrs)
        self.fields['guardian_number'].widget = forms.TextInput(attrs=phone_attrs)
        self.fields['emergency_phone'].widget = forms.TextInput(attrs=phone_attrs)
        
        # Text fields
        self.fields['telegram'].widget = forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '@username or 012345678'
        })
        
        # File fields
        file_accept = 'image/*,.pdf'
        for field in ['id_front', 'id_back', 'high_school_cert', 
                     'family_book', 'photo_4x6', 'computer_cert']:
            self.fields[field].widget = forms.FileInput(attrs={
                'class': 'form-control',
                'accept': file_accept
            })
        
        # Set default values
        self.fields['payment_amount'].initial = 25.00
        self.fields['current_country'].initial = 'Cambodia'
        self.fields['permanent_country'].initial = 'Cambodia'
        self.fields['nationality'].initial = 'Cambodian'
        
        # Add Bootstrap classes
        for field_name, field in self.fields.items():
            if field_name not in ['terms_agreed', 'apply_scholarship']:
                if field_name in ['shift', 'sex', 'education_level', 
                                 'career_type', 'payment_method', 'degree']:
                    field.widget.attrs.update({'class': 'form-select'})
                else:
                    field.widget.attrs.update({'class': 'form-control'})
            
            # Add required attribute for non-excluded fields
            if field.required:
                field.widget.attrs.update({'required': 'required'})