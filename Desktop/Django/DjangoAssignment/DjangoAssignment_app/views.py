from django.shortcuts import render
from rest_framework.views import APIView
from .models import Customer, Seller, Product, PlatformApiCall, Order
from rest_framework.response import Response
from rest_framework import status
from .serializer import CustomerSerializer
from django.db.models import Q
import ast
# Create your views here.

class addCustomer(APIView):
    def post(self,request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class customerView(APIView):
    def get(self, request):
        print("Request Query Params:", request)
        print("Request type:", type(request))
        print("Request type:", type(request.query_params))
        print("Request type:", request.query_params)
        customer_id = request.query_params.get('id', None)
        
        name = request.query_params.get('name', None)
        mobile = request.query_params.get('mobile', None)
        keyword = request.query_params.get('keyword', None)
        customers = Customer.objects.all()
        if customer_id:
            customer_list = ast.literal_eval(customer_id)
            customers = customers.filter(id__in=customer_list)
        if name:
            customers = customers.filter(name__icontains=name)
        if mobile:
            customers = customers.filter(mobile__icontains=mobile)
        if keyword:
            customers = customers.filter(Q(name__icontains=keyword) | Q(mobile__icontains=keyword))
        serializer = CustomerSerializer(customers, many=True)
        # return Response(serializer.data, status=status.HTTP_200_OK)
        print("Customers:", serializer)
        response = {
            'success': True,
            'data': serializer.data,
            'message': 'Customers retrieved successfully'            
        }

        return Response(response, status=status.HTTP_200_OK)
    
class customerById(APIView):
    def get(self, request, id):
        try:
            customer = Customer.objects.get(id=id)            
            serializer = CustomerSerializer(customer)
            response = {
                'success': True,
                'data': serializer.data,
                'message': 'Customer retrieved successfully',
            }
            return Response(response, status=status.HTTP_200_OK)
        except Customer.DoesNotExist:
            response = {
                'success': False,
                'message': 'Customer not found'
            }
            return Response(response, status=status.HTTP_404_NOT_FOUND)

class updateCustomer(APIView):
    def put(sef,request,id):
        try:
            customer = Customer.objects.get(id=id)
            serializer = CustomerSerializer(customer,data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        except Customer.DoesNotExist:
            response = {
                'success': False,
                'message': 'Customer not found'
            }
            return Response(response,status=status.HTTP_404_NOT_FOUND)
