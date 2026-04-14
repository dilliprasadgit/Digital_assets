from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class CreditHolders(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    holder_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    interest = models.DecimalField(max_digits=5, decimal_places=2)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.holder_name
