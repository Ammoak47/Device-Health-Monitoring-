from django.urls import path
from .views import system_health, latest_system_health

urlpatterns = [
    path('health/', system_health, name='health'),
     path('health/latest/', latest_system_health),
]
