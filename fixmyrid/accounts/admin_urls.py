from django.urls import path
from . import admin_views

app_name = 'admin_panel'

urlpatterns = [
    path('', admin_views.dashboard, name='dashboard'),
    path('mechanics/', admin_views.mechanic_approval, name='mechanic_approval'),
    path('mechanics/<int:pk>/verify/', admin_views.verify_mechanic, name='verify_mechanic'),
    path('mechanics/<int:pk>/reject/', admin_views.reject_mechanic, name='reject_mechanic'),
    path('customers/', admin_views.customer_management, name='customer_management'),
    path('bookings/', admin_views.bookings_view, name='bookings'),
    path('complaints/', admin_views.complaints_view, name='complaints'),
    path('complaints/<int:pk>/resolve/', admin_views.resolve_complaint, name='resolve_complaint'),
    path('reports/', admin_views.reports, name='reports'),
    path('services/', admin_views.manage_services, name='manage_services'),
]
