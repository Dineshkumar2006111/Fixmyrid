from django.urls import path
from . import views

app_name = 'api'

urlpatterns = [
    path('mechanics/nearby/', views.nearby_mechanics, name='nearby_mechanics'),
]
