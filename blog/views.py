from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome to blog")

def posts(request):
    return HttpResponse("Posts")