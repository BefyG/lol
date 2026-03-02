from django.shortcuts import  redirect ,render
from .models import UserRegistration

# Create your views here.
def index(request):
    if request.method == 'POST':
        first_name = request.POST.get("fname")
        last_name = request.POST.get("lname")
        email = request.POST.get("email")
        date_of_birth = request.POST.get("dob")

        query = UserRegistration(
            first_name=first_name,
            last_name=last_name,
            email=email,
            date_of_birth=date_of_birth
        )
        query.save()
        return redirect("/")
    return render(request, 'index.html')
def submit(request):
    if request.method == 'POST':
        first_name = request.POST.get("fname")
        last_name = request.POST.get("lname")
        email = request.POST.get("email")
        date_of_birth = request.POST.get("dob")

        query = UserRegistration(
            first_name=first_name,
            last_name=last_name,
            email=email,
            date_of_birth=date_of_birth
        )
        query.save()
        return redirect("/")
    return render(request, 'submit.html')