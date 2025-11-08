from django.db import models

# Create your models here.
class Customer(models.Model):  #Model CLass
  # cid=models.IntegerField() ID GEnerate automatically
  name=models.CharField(max_length=50)
  age=models.IntegerField()
  mobileno=models.CharField(max_length=13)
  city=models.CharField(max_length=50)
  def __str__(self):
    return self.name
  