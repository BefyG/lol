from django.contrib import admin
from .models import Product, Student, UserRegistration, speakout

# Register your models here.
admin.site.register(Product)
admin.site.register(Student)    
admin.site.register(UserRegistration)
admin.site.register(speakout)

