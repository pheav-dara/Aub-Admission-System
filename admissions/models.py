from django.db import models
from django.utils import timezone
from website.models import Program

class Application(models.Model):
    # Shift choices
    SHIFT_CHOICES = [
        ('Morning-M1', 'Morning-M1 (8:00 AM - 11:00 AM)'),
        ('Morning-Afternoon', 'Morning Afternoon (11:00 AM - 2:00 PM)'),
        ('Afternoon', 'Afternoon (2:15 PM - 5:15 PM)'),
        ('Evening', 'Evening (5:30 PM - 8:30 PM)'),
    ]
    
    # Sex choices
    SEX_CHOICES = [
        ('M', 'ប្រុស / Male'),
        ('F', 'ស្រី / Female'),
    ]
    
    # Education choices
    EDUCATION_CHOICES = [
        ('High School', 'មធ្យមសិក្សាទុយភូមិ (High School)'),
        ('Bachelor', 'បរិញ្ញាបត្រ (Bachelor)'),
        ('Fail BacII', 'ធ្លាក់មធ្យមសិក្សារទុយភូមិ (Fail BacII)'),
    ]
    
    # Career choices
    CAREER_CHOICES = [
        ('Student', 'សិស្ស / Student'),
        ('Employee', 'បុគ្គលិក / Employee'),
    ]
    
    # Payment choices
    PAYMENT_CHOICES = [
        ('scan', 'Scan KHQR (ACLEDA / ABA)'),
        ('later', 'Pay Later'),
    ]
    
    # Status choices
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('paid', 'Payment Completed'),
        ('enrolled', 'Enrolled'),
    ]
    
    # ========== APPLICATION ID ==========
    application_id = models.CharField(max_length=20, unique=True, blank=True)
    
    # ========== STEP 1: REGISTER INFORMATION ==========
    degree = models.CharField(max_length=20)
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='applications')
    shift = models.CharField(max_length=50, choices=SHIFT_CHOICES)
    subject1_grade = models.CharField(max_length=10)
    subject2_grade = models.CharField(max_length=10)
    
    # ========== STEP 2: STUDENT INFORMATION ==========
    first_name_kh = models.CharField(max_length=100)
    last_name_kh = models.CharField(max_length=100)
    first_name_en = models.CharField(max_length=100)
    last_name_en = models.CharField(max_length=100)
    sex = models.CharField(max_length=1, choices=SEX_CHOICES)
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=100, default='Cambodian')
    telegram = models.CharField(max_length=100, blank=True, null=True)
    father_name = models.CharField(max_length=200, blank=True, null=True)
    mother_name = models.CharField(max_length=200, blank=True, null=True)
    
    # ========== STEP 3: ADDRESS INFORMATION ==========
    # Current Address
    current_country = models.CharField(max_length=100, default='Cambodia')
    current_province = models.CharField(max_length=100)
    current_district = models.CharField(max_length=100)
    current_commune = models.CharField(max_length=100)
    current_village = models.CharField(max_length=100)
    
    # Permanent Address
    permanent_country = models.CharField(max_length=100, default='Cambodia')
    permanent_province = models.CharField(max_length=100)
    permanent_district = models.CharField(max_length=100)
    permanent_commune = models.CharField(max_length=100)
    permanent_village = models.CharField(max_length=100)
    
    # ========== STEP 4: EDUCATION INFORMATION ==========
    education_level = models.CharField(max_length=50, choices=EDUCATION_CHOICES)
    grade = models.CharField(max_length=10)
    exam_year = models.IntegerField(null=True, blank=True)
    bac_cert_code = models.CharField(max_length=50, blank=True, null=True)
    high_school_name = models.CharField(max_length=200, blank=True, null=True)
    high_school_location = models.CharField(max_length=200, blank=True, null=True)
    career_type = models.CharField(max_length=50, choices=CAREER_CHOICES, blank=True, null=True)
    organization = models.CharField(max_length=200, blank=True, null=True)
    
    # Scholarship
    apply_scholarship = models.BooleanField(default=False)
    scholarship_approved = models.BooleanField(default=False)
    
    # ========== STEP 5: CONTACT INFORMATION ==========
    phone_number = models.CharField(max_length=20)
    guardian_number = models.CharField(max_length=20)
    emergency_name = models.CharField(max_length=200, blank=True, null=True)
    emergency_relationship = models.CharField(max_length=100, blank=True, null=True)
    emergency_phone = models.CharField(max_length=20, blank=True, null=True)
    emergency_workplace = models.CharField(max_length=200, blank=True, null=True)
    
    # ========== DOCUMENTS ==========
    id_front = models.FileField(upload_to='applications/id_cards/%Y/%m/%d/')
    id_back = models.FileField(upload_to='applications/id_cards/%Y/%m/%d/')
    high_school_cert = models.FileField(upload_to='applications/certificates/%Y/%m/%d/')
    family_book = models.FileField(upload_to='applications/documents/%Y/%m/%d/')
    photo_4x6 = models.FileField(upload_to='applications/photos/%Y/%m/%d/')
    computer_cert = models.FileField(upload_to='applications/certificates/%Y/%m/%d/', blank=True, null=True)
    
    # ========== PAYMENT ==========
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    payment_status = models.BooleanField(default=False)
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=25.00)
    
    # ========== APPLICATION STATUS ==========
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)
    
    # ========== TIMESTAMPS ==========
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    
    # ========== TERMS AGREEMENT ==========
    terms_agreed = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Application'
        verbose_name_plural = 'Applications'
    
    def __str__(self):
        return f"{self.application_id} - {self.first_name_en} {self.last_name_en}"
    
    def save(self, *args, **kwargs):
        # Generate application ID if not exists
        if not self.application_id:
            import datetime
            now = datetime.datetime.now()
            year_month = now.strftime('%y%m')
            
            # Find the last application for this month
            last_app = Application.objects.filter(
                application_id__startswith=f'AUB-{year_month}-'
            ).order_by('-application_id').first()
            
            if last_app:
                last_num = int(last_app.application_id.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            
            self.application_id = f"AUB-{year_month}-{new_num:04d}"
        
        # Set submitted time if status changes from pending
        if not self.submitted_at and self.pk and self.status != 'pending':
            self.submitted_at = timezone.now()
        
        super().save(*args, **kwargs)
    
    @property
    def full_name_kh(self):
        return f"{self.first_name_kh} {self.last_name_kh}"
    
    @property
    def full_name_en(self):
        return f"{self.first_name_en} {self.last_name_en}"
    
    @property
    def current_address_full(self):
        return f"{self.current_village}, {self.current_commune}, {self.current_district}, {self.current_province}"
    
    @property
    def permanent_address_full(self):
        return f"{self.permanent_village}, {self.permanent_commune}, {self.permanent_district}, {self.permanent_province}"