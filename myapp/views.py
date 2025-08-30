from django.shortcuts import render

def home(request):
    return render(request, 'myapp/home.html')

def soft_computing_ml(request):
    return render(request, 'myapp/soft_computing_ml.html')

def contact(request):
    return render(request, 'myapp/contact.html')