from django.urls import path
from . import views

app_name = 'complaints'

urlpatterns = [
    path('raise/', views.raise_complaint, name='raise_complaint'),
    path('my/', views.my_complaints, name='my_complaints'),
]
