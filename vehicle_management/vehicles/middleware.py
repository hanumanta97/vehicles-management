
from django.http import HttpResponseForbidden
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class IPFilterMiddleware:
    """
    Custom middleware for IP filtering
    Implements OOP principles: Single Responsibility, Encapsulation
    
    Configuration in settings.py:
    ALLOWED_IPS = ['127.0.0.1', '::1', '192.168.1.100']
    IP_WHITELIST_ENABLED = True
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.allowed_ips = getattr(settings, 'ALLOWED_IPS', ['127.0.0.1', '::1'])
        self.whitelist_enabled = getattr(settings, 'IP_WHITELIST_ENABLED', False)
    
    def __call__(self, request):
        """Process request and check IP"""
        if self.whitelist_enabled:
            client_ip = self.get_client_ip(request)
            
            # Allow access to admin and static files
            if self.should_skip_check(request.path):
                return self.get_response(request)
            
            if not self.is_ip_allowed(client_ip):
                logger.warning(f"Access denied for IP: {client_ip}")
                return HttpResponseForbidden(
                    f"Access Denied: Your IP address ({client_ip}) is not authorized to access this resource."
                )
        
        response = self.get_response(request)
        return response
    
    def get_client_ip(self, request):
        """Extract client IP from request"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def is_ip_allowed(self, ip):
        """Check if IP is in allowed list"""
        return ip in self.allowed_ips
    
    def should_skip_check(self, path):
        """Skip IP check for certain paths"""
        skip_paths = ['/admin/', '/static/', '/media/']
        return any(path.startswith(skip_path) for skip_path in skip_paths)