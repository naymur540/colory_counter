from django.db import models
from django.contrib.auth.models import AbstractUser





class  CustomUserModel(AbstractUser):
       def __str__(self):
           return self.username
       

class ProfileModel(models.Model):
      user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE,related_name='profile')
      name = models.CharField(max_length=100, blank=True)
      age = models.PositiveIntegerField(null=True, blank=True)
      gender = models.CharField(max_length=10, choices=(('male', 'Male'), ('female', 'Female'), ('other', 'Other')), blank=True)
      weight = models.FloatField(null=True, blank=True)
      height = models.FloatField(null=True, blank=True)


class DailyCalorieConsumedModel(models.Model):
      user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE)
      item_name = models.CharField(max_length=100)
      calories = models.DecimalField( max_digits=10, decimal_places=2)
      date = models.DateField(auto_now_add=True)



class DailyTotalCalorieModel(models.Model):
    user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE)
    date = models.DateField()
    daily_total_calories_needed = models.DecimalField(max_digits=10, decimal_places=2)
    daily_total_calories_earned = models.DecimalField(max_digits=10, decimal_places=2)
    daily_total_calories_deficit = models.DecimalField(max_digits=10, decimal_places=2)


