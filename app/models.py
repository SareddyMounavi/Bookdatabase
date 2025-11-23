from django.db import models

# Create your models here.
class Book(models.Model):
    Book_category=models.CharField(max_length=100)
    Subject=models.CharField(max_length=100)
    Photo=models.CharField(max_length=100)
    Book_title=models.CharField(max_length=100)
    Price=models.CharField(max_length=100)
    Author=models.CharField(max_length=100)