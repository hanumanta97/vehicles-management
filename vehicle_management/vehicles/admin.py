
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Vehicle


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Custom User Admin with role management"""
    
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']
    list_filter = ['role', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    """Vehicle Admin interface"""
    
    list_display = ['vehicle_number', 'vehicle_type', 'vehicle_model', 'created_at', 'created_by']
    list_filter = ['vehicle_type', 'created_at']
    search_fields = ['vehicle_number', 'vehicle_model', 'vehicle_description']
    readonly_fields = ['created_at', 'updated_at', 'created_by']
    
    fieldsets = (
        ('Vehicle Information', {
            'fields': ('vehicle_number', 'vehicle_type', 'vehicle_model', 'vehicle_description')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        """Set created_by on save"""
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)