from django.db import models
from django.utils import timezone

class Program(models.Model):
    DEGREE_CHOICES = [
        ('Bachelor', 'Bachelor Degree'),
        ('Associate', 'Associate Degree'),
    ]
    
    FACULTY_CHOICES = [
        ('Finance & Accounting', 'Finance & Accounting'),
        ('Business & Management', 'Business & Management'),
        ('Technology & Engineering', 'Technology & Engineering'),
        ('Languages & Humanities', 'Languages & Humanities'),
        ('Law & Economics', 'Law & Economics'),
    ]
    
    name = models.CharField(max_length=200)
    degree_type = models.CharField(max_length=20, choices=DEGREE_CHOICES)
    faculty = models.CharField(max_length=50, choices=FACULTY_CHOICES)
    description = models.TextField()
    duration = models.CharField(max_length=50, default='4 years')
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    order = models.IntegerField(default=0)
    
    # Subject configuration fields
    subject1_label = models.CharField(max_length=100, default='Math / គណិតវិទ្យា')
    subject2_label = models.CharField(max_length=100, default='Civic / ពលរដ្ឋ')
    subject1_options = models.JSONField(default=list, help_text="JSON list of options")
    subject2_options = models.JSONField(default=list, help_text="JSON list of options")
    
    class Meta:
        ordering = ['order', 'name']
        unique_together = ['name', 'degree_type']  # Prevent duplicates
    
    def __str__(self):
        return f"{self.name} ({self.get_degree_type_display()})"
    
    @property
    def tuition_display(self):
        return f"${self.tuition_fee:,.0f}/year"