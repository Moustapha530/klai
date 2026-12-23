from django.urls import path, include

urlpatterns = [
    path('', include('apps.home.urls'))
]
