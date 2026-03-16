from django.shortcuts import render,redirect
from django.contrib import messages
from .forms import CustomerUserForm
from django.contrib.auth import authenticate,login,logout
from .models import *

# Create your views here.

def home(request):
    movie=Movie.objects.filter(trending=1)
    return render (request,'cine/index.html',{'movie':movie})

def register(request):
    form=CustomerUserForm()
    if request.method=='POST':
        form=CustomerUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Registration is Success You Can Login')
            return redirect('/login')
    return render (request, 'cine/register.html',{'form':form})

def login_page(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        if request.method=='POST':
            name=request.POST.get('username')
            pwd=request.POST.get('password')
            user=authenticate(request,username=name,password=pwd)
            if user is not None:
                login(request,user)
                messages.success(request,'Login Successfully')
                return redirect('/')
            else:
                messages.error(request,'Invalid Credentials')
                return redirect('/')
    return render(request,'cine/login.html')

def logout_page(request):
    if request.user.is_authenticated:
        logout(request,)
        messages.success(request,'Logout Successfully')
        return redirect('/')

def gener(request):
    geners=Geners.objects.all()
    return render(request,'cine/geners.html',{'geners':geners})

def genreview(request,name):
    if(Geners.objects.filter(name=name)):
        movie=Movie.objects.filter(geners__name=name)
        return render(request,'cine/moviess/index.html',{'movie':movie,'geners__name':name})
    else:
        messages.warning(request,'No such Category Found')
        return redirect ('gener')
    