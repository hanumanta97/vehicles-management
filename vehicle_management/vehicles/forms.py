
from django import forms
from .models import Vehicle, VehicleType
import bleach


class XSSProtectionMixin:
    """
    Mixin to sanitize form data against XSS attacks
    Implements OOP principles: Composition, Reusability
    """
    
    def clean(self):
        """Sanitize all text fields"""
        cleaned_data = super().clean()
        for field_name, value in cleaned_data.items():
            if isinstance(value, str):
                # Remove potentially malicious tags and attributes
                cleaned_data[field_name] = bleach.clean(
                    value,
                    tags=[],  # No HTML tags allowed
                    attributes={},
                    strip=True
                )
        return cleaned_data


class VehicleForm(XSSProtectionMixin, forms.ModelForm):
    """
    Vehicle form with XSS protection and validation
    Implements OOP principles: Inheritance, Data validation
    """
    
    vehicle_number = forms.CharField(
        max_length=15,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter vehicle number (e.g., MH01AB1234)',
            'pattern': '[A-Z0-9]{1,15}',
            'title': 'Only uppercase letters and numbers allowed'
        })
    )
    
    vehicle_type = forms.ChoiceField(
        choices=VehicleType.choices,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    vehicle_model = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter vehicle model (e.g., Honda Activa)'
        })
    )
    
    vehicle_description = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Enter vehicle description (optional)'
        })
    )
    
    class Meta:
        model = Vehicle
        fields = ['vehicle_number', 'vehicle_type', 'vehicle_model', 'vehicle_description']
    
    def clean_vehicle_number(self):
        """Validate and sanitize vehicle number"""
        vehicle_number = self.cleaned_data.get('vehicle_number', '').upper()
        vehicle_number = bleach.clean(vehicle_number, tags=[], strip=True)
        
        # Check for alphanumeric only
        if not vehicle_number.isalnum():
            raise forms.ValidationError('Vehicle number must contain only letters and numbers')
        
        return vehicle_number
    
    def clean_vehicle_model(self):
        """Sanitize vehicle model"""
        vehicle_model = self.cleaned_data.get('vehicle_model', '')
        return bleach.clean(vehicle_model, tags=[], strip=True)
    
    def clean_vehicle_description(self):
        """Sanitize vehicle description"""
        description = self.cleaned_data.get('vehicle_description', '')
        return bleach.clean(description, tags=[], strip=True)