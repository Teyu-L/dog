from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('breeds/', views.get_breeds, name='breeds'),
    path('input/', views.input_breeds, name='input'),
    path('photos/', views.get_photos, name='photos'),
]