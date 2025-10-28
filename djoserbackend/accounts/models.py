from django.db import models

# Create your models here.
class CustomUser(models.Model):
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

Role_CHOICES = (
    ('admin', 'Admin'),
    ('user', 'User'),
    ('Stocker', 'Stocker'),
    ('Client', 'Client'),
)

role = models.CharField(max_length=20, choices=Role_CHOICES, default='user')
