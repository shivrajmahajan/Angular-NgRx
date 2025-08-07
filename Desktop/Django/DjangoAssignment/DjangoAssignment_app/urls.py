from .views import customerById, customerView ,addCustomer,updateCustomer
from django.urls import path

urlpatterns = [
    path('customers/', customerView.as_view(), name='customer-list'),
    path('customers/<int:id>', customerById.as_view(), name='customer-detail'),
    path('add-customer/', addCustomer.as_view(), name='add-customer'),
    path('update-customer/<int:id>', updateCustomer.as_view(), name='update-customer'),
]
