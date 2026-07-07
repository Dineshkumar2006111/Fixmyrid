"""fixmyrid URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views

urlpatterns = [
    path('django-admin/', admin.site.urls),

    path('', core_views.home, name='home'),
    path('about/', core_views.about, name='about'),
    path('services/', core_views.services_page, name='services_page'),
    path('contact/', core_views.contact, name='contact'),
    path('faqs/', core_views.faqs, name='faqs'),

    path('accounts/', include('accounts.urls')),
    path('customer/', include('customer.urls')),
    path('mechanic/', include('mechanic.urls')),
    path('bookings/', include('bookings.urls')),
    path('reviews/', include('reviews.urls')),
    path('complaints/', include('complaints.urls')),
    path('admin-panel/', include('accounts.admin_urls')),
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
