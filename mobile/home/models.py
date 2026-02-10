from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Phone(models.Model):
    name_brand = models.ForeignKey('Brand', on_delete=models.RESTRICT,null=True,blank=True)
    price = models.IntegerField(null=True,blank=True)
    name = models.CharField(max_length=100,null=True,blank=True)
    image = models.ImageField(upload_to='phones/', null=True, blank=True)
    def __str__(self):
       return self.name
class Customer(models.Model):
    user = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    numberphone = models.FloatField(null=True,blank=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.user
class Addresses(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.RESTRICT,null=True,blank=True)
    street = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.street}, {self.city}, {self.state}"
class Brand(models.Model):
    name_brand = models.CharField(max_length=100)
    def __str__(self):
        return self.name_brand
class version(models.Model):
    version_name = models.CharField(max_length=100)
    def __str__(self):
        return self.version_name
class Color(models.Model):
    color_name = models.CharField(max_length=100)
    def __str__(self):
        return self.color_name
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.RESTRICT,null=True,blank=True)
    name = models.ForeignKey(Phone, on_delete=models.RESTRICT,null=True,blank=True)
    version = models.ForeignKey(version, on_delete=models.RESTRICT,null=True,blank=True)
    color = models.ForeignKey(Color, on_delete=models.RESTRICT,null=True,blank=True)
    address = models.CharField(max_length=255, null=True, blank=True)
    quantity = models.IntegerField(null=True,blank=True)
    creat_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f" {self.id} {self.user}"
    