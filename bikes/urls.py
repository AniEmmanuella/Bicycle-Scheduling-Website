from django.urls import path
from . import views

app_name = 'bikes'

urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('bike/<int:pk>/', views.bike_detail, name='bike_detail'),
]
