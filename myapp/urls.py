from django.urls import path
from .views import get_clients, delete_client

urlpatterns = [
    path('clients/', get_clients, name='get_clients'),
    path('clients/delete/<int:pk>/', delete_client, name='delete_client'),
]
