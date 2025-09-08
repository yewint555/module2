from django.urls import path
from .views import Home_view

urlpatterns = [
    path('home/',Home_view,name="home")
]