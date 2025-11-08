from django.db import models

# Create your models here.
class Student(models.Model):
  name=models.CharField(max_length=50,null=False,blank=False)
  age=models.IntegerField()
  mobileno=models.CharField(max_length=15)
  pic=models.ImageField(null=True,blank=True)
  created_date=models.DateTimeField(auto_now_add=True) #auto_now_add ek hee bar at the of creation
  last_modified_date=models.DateTimeField(auto_now=True) #auto_now ek hee update pe chalata hai
  def __str__(self):
    return self.name

class Courses(models.Model):
  name=models.CharField(max_length=50)
  students=models.ManyToManyField(Student,blank=True)
  def __str__(self):
    return self.name


class PaymentDetails(models.Model):
  amount=models.IntegerField()
  payment_mode=models.CharField(max_length=200,choices=[('CC','Credit Card'),('DC','Debit Card'),('UP','UPI'),('PT','PayTM')])
  payment_date=models.DateTimeField(auto_now=True)
  student=models.ForeignKey(Student,null=True,blank=True,on_delete=models.CASCADE)
  