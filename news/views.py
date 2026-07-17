from django.http import HttpResponse
from django.shortcuts import redirect

def index(request):
    return redirect("article", 1)

def articles(request, id):
    return HttpResponse(f"article id = {id}")