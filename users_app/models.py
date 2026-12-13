from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100, null=True)
    e_mail = models.EmailField(max_length=90)
    ROLE_CHOICES = (
        ("admin", "Administrator"),
        ("moderator", "Moderator"),
        ("user", "User"),
    ) 
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    age = models.IntegerField(null=True)

#Модель Task

#Модель Пост

#Модель коментар