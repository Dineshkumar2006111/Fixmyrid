from django.urls import path
from . import views

app_name = 'mechanic'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('requests/<int:pk>/', views.request_detail, name='request_detail'),
    path('requests/<int:pk>/accept/', views.accept_request, name='accept_request'),
    path('requests/<int:pk>/reject/', views.reject_request, name='reject_request'),
    path('requests/<int:pk>/status/<str:new_status>/', views.update_status, name='update_status'),
    path('jobs/', views.my_jobs, name='my_jobs'),
    path('profile/', views.profile_view, name='profile'),
    path('availability/', views.availability, name='availability'),
    path('reviews/', views.reviews_view, name='reviews'),
]
