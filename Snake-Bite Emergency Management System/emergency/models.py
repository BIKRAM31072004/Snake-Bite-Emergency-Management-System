from django.db import models
from django.contrib.auth.models import User

# 1. User Profile for 5-tier Hierarchy Roles & Registration
class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('department', 'Department Login'),
        ('state', 'State Login'),
        ('district', 'District Login'),
        ('sub_branch', 'Sub-Branch Login'),
        ('user', 'User Login'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    # Hierarchical scope fields
    state_name = models.CharField(max_length=100, blank=True, null=True)
    district_name = models.CharField(max_length=100, blank=True, null=True)
    sub_branch = models.ForeignKey('SubBranch', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"


# 2. Sub-Branch Details
class SubBranch(models.Model):
    name = models.CharField(max_length=100, unique=True)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    antivenom_available = models.BooleanField(default=True)
    antivenom_count = models.IntegerField(default=10)
    doctor_name = models.CharField(max_length=100)
    doctor_phone = models.CharField(max_length=15)
    rescue_team_lead = models.CharField(max_length=100)
    rescue_team_phone = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} ({self.district}, {self.state})"


# 3. Emergency Snake Bite Report
class SnakeBiteEmergency(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    patient_name = models.CharField(max_length=100)
    patient_phone = models.CharField(max_length=15)
    bite_photo = models.ImageField(upload_to='bite_photos/')
    nearest_sub_branch = models.ForeignKey(SubBranch, on_delete=models.SET_NULL, null=True)
    
    venomous_status = models.CharField(max_length=50, default='Pending Analysis')
    golden_hour_time = models.DateTimeField(auto_now_add=True)
    recovery_status = models.CharField(
        max_length=30, 
        choices=[('Under Treatment', 'Under Treatment'), ('Recovered', 'Recovered'), ('Critical', 'Critical')],
        default='Under Treatment'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Emergency: {self.patient_name} - {self.recovery_status}"