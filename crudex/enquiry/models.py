from django.db import models

class Enquiry(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    address=models.TextField()
    phone=models.CharField(max_length=15)

def __str__(self):
    return f'{self.name}'


# Create your models here.
