from django.shortcuts import render,HttpResponse
from .forms import Stu_Form

# Create your views here.
def reg(request):
    form=Stu_Form()
    if request.method=='POST':
        form=Stu_Form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse('<h1>Registered Successfully')
        else:
            return render(request,'all.html',{'form':form})
    
    return render(request,'all.html',{'form':form})