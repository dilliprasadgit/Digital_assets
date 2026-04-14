from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Nominee(models.Model):
    father = models.ForeignKey(User, on_delete=models.CASCADE, related_name="father")
    son = models.ForeignKey(User, on_delete=models.CASCADE, related_name="son")

    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.son.username} → {self.father.username}"