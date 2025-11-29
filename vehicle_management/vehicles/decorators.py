
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from functools import wraps


def role_required(permission_method):
    """
    Decorator factory for role-based access control
    Implements OOP principles: Decorator pattern, Abstraction
    
    Usage:
        @role_required('can_create')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            user = request.user
            
            # Check if user has the required permission
            if hasattr(user, permission_method):
                has_permission = getattr(user, permission_method)()
                if has_permission:
                    return view_func(request, *args, **kwargs)
            
            # Return error response for AJAX requests
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': 'You do not have permission to perform this action.'
                }, status=403)
            
            # Return error for regular requests
            return JsonResponse({
                'success': False,
                'message': 'Access Denied: Insufficient permissions.'
            }, status=403)
        
        return wrapper
    return decorator


def super_admin_required(view_func):
    """Decorator for super admin only views"""
    return role_required('can_create')(view_func)


def admin_required(view_func):
    """Decorator for admin and super admin views"""
    return role_required('can_edit')(view_func)


def authenticated_required(view_func):
    """Decorator for any authenticated user"""
    return role_required('can_view')(view_func)