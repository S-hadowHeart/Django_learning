from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello,world. you are cool person")
    return render(request,'site/index.html')  # you need go setting.py templates's dirs  templates... 
    
def about(request):
    return HttpResponse("About world i can't tell you")

def contact(request):
    return HttpResponse("you have nice firends")


# go in utls.py to set path