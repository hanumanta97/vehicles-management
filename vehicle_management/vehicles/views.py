
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from .models import Vehicle
from .forms import VehicleForm
from .decorators import super_admin_required, admin_required, authenticated_required
import json


@login_required
def index(request):
    """
    Main page - Single page application
    Implements OOP principles: Separation of concerns
    """
    context = {
        'user': request.user,
        'can_create': request.user.can_create(),
        'can_edit': request.user.can_edit(),
        'can_delete': request.user.can_delete(),
    }
    return render(request, 'vehicles/index.html', context)


def login_page(request):
    """Display login page"""
    if request.user.is_authenticated:
        return redirect('vehicles:index')
    return render(request, 'vehicles/login.html')


@require_http_methods(["POST"])
@csrf_exempt
def login_view(request):
    """User login endpoint"""
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return JsonResponse({
                'success': True,
                'message': 'Login successful',
                'user': {
                    'username': user.username,
                    'role': user.get_role_display(),
                    'can_create': user.can_create(),
                    'can_edit': user.can_edit(),
                    'can_delete': user.can_delete(),
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Invalid username or password'
            }, status=401)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


@require_http_methods(["POST"])
@csrf_exempt
def logout_view(request):
    """User logout endpoint"""
    logout(request)
    return JsonResponse({ 
        'success': True,
        'message': 'Logout successful'
    })


@authenticated_required
@require_http_methods(["GET"])
def vehicle_list(request):
    """
    List all vehicles (Read operation)
    All authenticated users can view
    """
    try:
        vehicles = Vehicle.objects.all().values(
            'id', 'vehicle_number', 'vehicle_type', 
            'vehicle_model', 'vehicle_description',
            'created_at', 'updated_at'
        )
        
        return JsonResponse({
            'success': True,
            'data': list(vehicles),
            'permissions': {
                'can_create': request.user.can_create(),
                'can_edit': request.user.can_edit(),
                'can_delete': request.user.can_delete(),
            }
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


@authenticated_required
@require_http_methods(["GET"])
def vehicle_detail(request, pk):
    """
    Get single vehicle details (Read operation)
    All authenticated users can view
    """
    try:
        vehicle = get_object_or_404(Vehicle, pk=pk)
        
        return JsonResponse({
            'success': True,
            'data': {
                'id': vehicle.id,
                'vehicle_number': vehicle.vehicle_number,
                'vehicle_type': vehicle.vehicle_type,
                'vehicle_model': vehicle.vehicle_model,
                'vehicle_description': vehicle.vehicle_description,
                'created_at': vehicle.created_at.isoformat(),
                'updated_at': vehicle.updated_at.isoformat(),
            }
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


@super_admin_required
@require_http_methods(["POST"])
@csrf_exempt
def vehicle_create(request):
    """
    Create new vehicle (Create operation)
    Only Super Admin can create
    """
    try:
        data = json.loads(request.body)
        form = VehicleForm(data)
        
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.created_by = request.user
            vehicle.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Vehicle created successfully',
                'data': {
                    'id': vehicle.id,
                    'vehicle_number': vehicle.vehicle_number,
                    'vehicle_type': vehicle.vehicle_type,
                    'vehicle_model': vehicle.vehicle_model,
                    'vehicle_description': vehicle.vehicle_description,
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Validation error',
                'errors': form.errors
            }, status=400)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


@admin_required
@require_http_methods(["PUT"])
@csrf_exempt
def vehicle_update(request, pk):
    """
    Update vehicle (Update operation)
    Admin and Super Admin can edit
    """
    try:
        vehicle = get_object_or_404(Vehicle, pk=pk)
        data = json.loads(request.body)
        form = VehicleForm(data, instance=vehicle)
        
        if form.is_valid():
            vehicle = form.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Vehicle updated successfully',
                'data': {
                    'id': vehicle.id,
                    'vehicle_number': vehicle.vehicle_number,
                    'vehicle_type': vehicle.vehicle_type,
                    'vehicle_model': vehicle.vehicle_model,
                    'vehicle_description': vehicle.vehicle_description,
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Validation error',
                'errors': form.errors
            }, status=400)
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)


@super_admin_required
@require_http_methods(["DELETE"])
@csrf_exempt
def vehicle_delete(request, pk):
    """
    Delete vehicle (Delete operation)
    Only Super Admin can delete
    """
    try:
        vehicle = get_object_or_404(Vehicle, pk=pk)
        vehicle_number = vehicle.vehicle_number
        vehicle.delete()
        
        return JsonResponse({
            'success': True,
            'message': f'Vehicle {vehicle_number} deleted successfully'
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)