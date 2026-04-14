from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Nominee(models.Model):
    father = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="nominee_fathers"   # ✅ unique name
    )

    son = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="nominee_sons"      # ✅ unique name
    )

    relationship = models.CharField(max_length=100, blank=True)

    is_claimed = models.BooleanField(default=False)   # son submitted request
    is_approved = models.BooleanField(default=False) # admin approved

    death_certificate = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
