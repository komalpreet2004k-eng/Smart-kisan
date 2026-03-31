from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    crop_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    amount = models.IntegerField()
    date = models.DateField(default=timezone.now)
    notes = models.TextField()

    def __str__(self):
        return self.crop_name


class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    source = models.CharField(max_length=100)
    amount = models.IntegerField()
    date = models.DateField(default=timezone.now)

    def __str__(self):
        return self.source


class Sponsor(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()

    email = models.EmailField()
    phone = models.CharField(max_length=15)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
