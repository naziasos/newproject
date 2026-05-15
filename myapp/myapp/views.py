from django.shortcuts import render
from apps.models import App
def home(request):
    a=App.objects.all()
    return render(request,template_name='home.html',context={"a":a})