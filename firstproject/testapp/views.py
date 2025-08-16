from django.shortcuts import render
from django.http import HttpResponse 


# Create your views here.

def display(request):
    print("hello views user")
    print("world")
    s='<h1>Welcome to DURGA django classes...purely Nursely level classes</h1>  '
    return HttpResponse(s)
