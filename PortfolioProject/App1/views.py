from django.shortcuts import render,redirect
# Create your views here.
from .models import Contact


def home(request):
    return render(request, 'base.html') 
def about(request):
    return render(request, 'about.html')
def services(request):
    return render(request, 'services.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contactt = request.POST.get('contact')
        message = request.POST.get('message')

        # Save to DB
        Contact.objects.create(
            name=name,
            email=email,
            contactt=contactt,
            message=message
        )

        return redirect('home')  # or show success message

    return render(request, 'contact.html')