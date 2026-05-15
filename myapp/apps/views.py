from django.shortcuts import render,redirect
from .forms import AddApp
def create_app(request):
    if request.method=='POST':
        form=AddApp(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form=AddApp()

    return render(request,template_name='forms.html',context={"form":form})