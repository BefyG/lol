from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    stock = models.IntegerField()
    image = models.ImageField(upload_to='products/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
class Student(models.Model):
    First_name = models.CharField(max_length=50)
    Last_name = models.CharField(max_length=50)
    Birth_date = models.DateField()
    age = models.IntegerField()
    email = models.EmailField()
    image = models.ImageField(upload_to='students/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  
    
    def __str__(self):
        return f"{self.First_name} {self.Last_name}" 


class UserRegistration(models.Model):
        first_name = models.CharField(max_length=50)
        last_name = models.CharField(max_length=50)
        email = models.EmailField(unique=True)
        date_of_birth = models.DateField()

        def __str__(self):
            return self.first_name
        
class speakout(models.Model):
    full_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    interest = models.CharField(max_length=100)
    your_thoughts = models.TextField()  
    def __str__(self):
        return self.full_name