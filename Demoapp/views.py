from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def myfunction(request):
    return HttpResponse("Hello")
def new_function(request):
    return HttpResponse("<h1>introduction to Django</h1>")