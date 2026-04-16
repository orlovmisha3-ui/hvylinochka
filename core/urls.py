from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('delivery/', views.delivery, name='delivery'),
    path('contacts/', views.contacts),
    path('about/', views.about),
    path('register/', views.register),
    path('my-orders/', views.my_orders, name='my_orders'),
]