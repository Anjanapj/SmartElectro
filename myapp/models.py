from django.db import models

from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUSer(AbstractUser):
    usertype=models.CharField(max_length=20,null=True)
    viewpass=models.CharField(max_length=20,null=True)

class Seller(models.Model):
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to="seller/")
    proof = models.FileField(upload_to="seller/")
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    user=models.ForeignKey(CustomUSer, on_delete=models.CASCADE,null=True)


class Customer(models.Model):
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to="seller/")
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    user=models.ForeignKey(CustomUSer, on_delete=models.CASCADE,null=True)



class Product(models.Model):
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    ram_gb = models.IntegerField()
    storage_gb = models.IntegerField()
    battery_health = models.IntegerField()
    age_years = models.IntegerField()
    original_price = models.FloatField()
    condition = models.CharField(max_length=50)
    predicted_price = models.FloatField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="products/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model_name}"


class Wishlist(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('customer', 'product')

    def __str__(self):
        return f"{self.customer.name} - {self.product.brand} {self.product.model_name}"


class PurchaseRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'requested'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('completed', 'Completed')], default='unpaid')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delivery_status = models.CharField(max_length=20, default='not_delivered')

    class Meta:
        ordering = ['-created_at']
        unique_together = ('customer', 'product')

    def __str__(self):
        return f"{self.customer.name} - {self.product.brand} {self.product.model_name} ({self.status})"
    







class ChatRoom(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer} - {self.seller} - {self.product}"


class Message(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE)
    sender = models.ForeignKey(CustomUSer, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} - {self.message[:20]}"
    




