from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15, null=True,blank=True)
    # user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    def __str__(self):
        return self.name

class Seller(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    # user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    def __str__(self):
        return self.name

class PlatformApiCall(models.Model):
    requested_url = models.URLField(max_length=200, null=True, blank=True)
    requested_data = models.JSONField(null=True, blank=True)
    response_data = models.JSONField(null=True, blank=True) # To store the response from the API call
    def __str__(self):
        return self.requested_url

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, null=True, blank=True)
    product = models.ManyToManyField(Product, blank=True)
    Amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    def __str__(self):
        return self.customer.name
  