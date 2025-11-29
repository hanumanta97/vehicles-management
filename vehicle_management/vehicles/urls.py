

from django.urls import path
from . import views

app_name = 'vehicles'

urlpatterns = [
    # Main page
    path('', views.index, name='index'),
    path('login/', views.login_page, name='login_page'),
    
    # Authentication
    path('api/login/', views.login_view, name='login'),
    path('api/logout/', views.logout_view, name='logout'),
    
    # Vehicle CRUD operations
    path('api/vehicles/', views.vehicle_list, name='vehicle_list'),
    path('api/vehicles/create/', views.vehicle_create, name='vehicle_create'),
    path('api/vehicles/<int:pk>/', views.vehicle_detail, name='vehicle_detail'),
    path('api/vehicles/<int:pk>/update/', views.vehicle_update, name='vehicle_update'),
    path('api/vehicles/<int:pk>/delete/', views.vehicle_delete, name='vehicle_delete'),
]


