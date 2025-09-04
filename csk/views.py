from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse("MS.Dhoni is the captain of csk")
def vicecaptain(request):
    return HttpResponse("Rahul tripathi is the  vicecaptain of csk")

