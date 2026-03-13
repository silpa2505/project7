from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def sample(request):
    d={'name':'puru','age':19}
    return render(request,'mom.html',d)
