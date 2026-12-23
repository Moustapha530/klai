from django.urls import path
from .views import health

app_name = 'home'
urlpatterns = [
    path('health/', health, name='health_check')
]