from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class BankDetails(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bank_name = models.CharField(max_length=255)
    branch_details = models.TextField(blank=True, null=True)
    account_number = models.CharField(max_length=100)
    ifsc_code = models.CharField(max_length=100)
    type_of_account = models.CharField(max_length=100)
    contact_details_of_officials = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
                                                                     
    def __str__(self):                                                   
        return f"{self.user.username} - {self.bank_name}"