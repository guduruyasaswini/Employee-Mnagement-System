from django.db import models
from django.urls import reverse

# Create your models here.



class Employee(models.Model):
    emp_full_name = models.CharField(max_length=100)
    emp_id = models.CharField(max_length=20, unique=True)
    Designation = models.CharField(max_length=100)
   
    Department = models.CharField(max_length=100)
    Annual_ctc = models.DecimalField(max_digits=10, decimal_places=2)
    Experience = models.DecimalField(max_digits=4, decimal_places=1) 


class JobOpening(models.Model):
    role = models.CharField(max_length=100)
    experience = models.CharField(max_length=50)
    skills = models.TextField()
    current_ctc = models.DecimalField(max_digits=10, decimal_places=2)
    notice_period = models.CharField(max_length=50)



class Calendar(models.Model):
    date = models.DateField(max_length=100)
    occasion = models.TextField(max_length=100)

class Latestnews(models.Model):
    title = models.CharField(max_length=200)
    details = models.TextField()    

    def get_absolute_url(self):
        return reverse('v',kwargs={'pk':self.pk})












    
 
 

 

    
