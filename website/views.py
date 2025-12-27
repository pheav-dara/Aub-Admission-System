from django.shortcuts import render

# Create your views here.
def aub_website(request):
    return render(request, "website/index.html")

def programs(request):
    return render(request, "website/programs.html")