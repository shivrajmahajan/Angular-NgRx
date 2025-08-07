from .models import Customer, Seller, Product, PlatformApiCall, Order
from rest_framework.serializers import ModelSerializer,Serializer

class CustomerSerializer(ModelSerializer):
    class Meta:
        model = Customer
        # fields = ['name']
        fields = '__all__'

   

