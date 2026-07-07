from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('book/<int:mechanic_id>/', views.book_mechanic, name='book_mechanic'),
    path('<int:pk>/', views.booking_detail, name='booking_detail'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel_booking'),
]
