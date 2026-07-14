from django.http import HttpResponse

def index(request):
    return HttpResponse("women app page.")

def categories(request):
    return HttpResponse("<h1>Categories titles</h1>")

def about(request):
    return HttpResponse("About page")

def contact(request):
    return HttpResponse("Contact page")