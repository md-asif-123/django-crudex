from django.db import models
class Service(models.Model):
    service_icon=models.CharField(max_length=50)
    service_title=models.CharField(max_length=50)
    service_image=models.FileField(upload_to='service/',blank=True,null=True)
    service_desc=models.TextField()

def __str__(self):
    return f'{self.service_title}'

# Create your models here.
