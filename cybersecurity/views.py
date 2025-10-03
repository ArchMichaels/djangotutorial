from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return HttpResponse("Hello World! Welcome to my cybersecurity website!")



def reviews(request):
    return HttpResponse("Welcome to our review Page")

def home(request):
    return render(request,"cybersecurity/home.html")

def tech_shop_page(request):
    return HttpResponse("this is tech_shop_page")

def news(request):
    return HttpResponse("welcome to the our news page")

def antivirusreviews(request):
    return HttpResponse("welcome to our Antivirus Page")

def computerreviews(request):
    return HttpResponse("Welcome to our Computer reviews page ")
