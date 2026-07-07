from django.urls import path
from . import views

app_name = 'customer'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('vehicles/add/', views.add_vehicle, name='add_vehicle'),
    path('find-mechanic/', views.find_mechanic, name='find_mechanic'),
    path('mechanics/', views.mechanic_list, name='mechanic_list'),
    path('bookings/history/', views.booking_history, name='booking_history'),
    path('profile/', views.profile, name='profile'),
]
