
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class Role(models.TextChoices):
    """Enumeration for user roles"""
    SUPER_ADMIN = 'SUPER_ADMIN', 'Super Admin'
    ADMIN = 'ADMIN', 'Admin'
    USER = 'USER', 'User'


class VehicleType(models.TextChoices):
    """Enumeration for vehicle types"""
    TWO_WHEELER = 'TWO', 'Two Wheeler'
    THREE_WHEELER = 'THREE', 'Three Wheeler'
    FOUR_WHEELER = 'FOUR', 'Four Wheeler'


class CustomUser(AbstractUser):
    """
    Custom User model with role-based access control
    Implements OOP principles: Encapsulation, Inheritance
    """
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.USER
    )
    
    class Meta:
        db_table = 'custom_user'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def is_super_admin(self):
        """Check if user has super admin privileges"""
        return self.role == Role.SUPER_ADMIN or self.is_superuser
    
    def is_admin(self):
        """Check if user has admin privileges"""
        return self.role == Role.ADMIN or self.is_super_admin()
    
    def can_create(self):
        """Check if user can create records"""
        return self.is_super_admin()
    
    def can_edit(self):
        """Check if user can edit records"""
        return self.is_super_admin() or self.is_admin()
    
    def can_delete(self):
        """Check if user can delete records"""
        return self.is_super_admin()
    
    def can_view(self):
        """Check if user can view records"""
        return True  # All authenticated users can view
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Vehicle(models.Model):
    """
    Vehicle model with validation and business logic
    Implements OOP principles: Encapsulation, Data validation
    """
    
    vehicle_number_validator = RegexValidator(
        regex=r'^[A-Z0-9]{1,15}$',
        message='Vehicle number must be alphanumeric (uppercase) and max 15 characters'
    )
    
    vehicle_number = models.CharField(
        max_length=15,
        unique=True,
        validators=[vehicle_number_validator],
        help_text='Enter vehicle number (alphanumeric, uppercase)'
    )
    
    vehicle_type = models.CharField(
        max_length=10,
        choices=VehicleType.choices,
        help_text='Select vehicle type'
    )
    
    vehicle_model = models.CharField(
        max_length=100,
        help_text='Enter vehicle model name'
    )
    
    vehicle_description = models.TextField(
        blank=True,
        null=True,
        help_text='Enter vehicle description (optional)'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        related_name='vehicles_created'
    )
    
    class Meta:
        db_table = 'vehicles'
        ordering = ['-created_at']
        verbose_name = 'Vehicle'
        verbose_name_plural = 'Vehicles'
    
    def __str__(self):
        return f"{self.vehicle_number} - {self.vehicle_model}"
    
    def get_type_display_full(self):
        """Get full display name for vehicle type"""
        return dict(VehicleType.choices).get(self.vehicle_type, self.vehicle_type)
    
    def clean(self):
        """Custom validation"""
        from django.core.exceptions import ValidationError
        if self.vehicle_number:
            self.vehicle_number = self.vehicle_number.upper()
        super().clean()
    
    def save(self, *args, **kwargs):
        """Override save to ensure validation"""
        self.full_clean()
        super().save(*args, **kwargs)