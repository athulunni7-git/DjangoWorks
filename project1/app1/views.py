from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.


def home(request):

    return HttpResponse("welcome to django")


def index(request):

    return HttpResponse("index page")