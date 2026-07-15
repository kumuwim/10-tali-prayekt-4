from django.db import models

class Product(models.Model):

    name=models.CharField(blank=False,max_length=100,null=False)
    price=models.PositiveIntegerField(blank=False,default=0)
    created_at=models.TimeField(auto_now_add=True)
    created_date=models.DateField(auto_now_add=True)
    update_at=models.TimeField(auto_now=True)
    discriptions=models.TextField()


def __str__(self):
    return self.name





# Create your models here.


