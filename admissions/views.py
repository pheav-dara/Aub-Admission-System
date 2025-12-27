from django.shortcuts import render

# Create your views here.
def application_form(request):
    return render(request, "admissions/application-form.html")

