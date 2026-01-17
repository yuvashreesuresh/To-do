from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def register(request):
    if request.method == 'POST':
        User.objects.create_user(
            first_name = request.POST['firstname'],
            last_name = request.POST['lastname'],
            username = request.POST['username'],
            password = request.POST['password'],
            email = request.POST['email'],
        )
        return redirect('login')
    return render(request,'register.html')

def login_(request):
    if request.method == 'POST':
        a = authenticate(username=request.POST.get('username'),password=request.POST.get('password'))
        if a:
            login(request,a) #session
            return redirect('home')
        else:
            return render(request,'login',{'status':True})
    return render(request,'login.html')

@login_required
def logout_(request):
    logout(request) #end of session
    return redirect('login') #'login' is name attribute value

def forget_pass(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        try:
            u = User.objects.get(username=username)
            request.session['fp_user']=u.username
            return redirect('new_pass')
        except User.DoesNotExist:
            return render(request,'forget_pass.html',{'wrong':True})
    return render(request,'forget_pass.html')

def new_pass(request):
    username = request.session.get('fp_user')
    if username is None:
        return redirect('forget')
    u = User.objects.get(username=username)
    if request.method == 'POST':
        new = request.POST.get('new_pw')
        u.set_password(new)
        u.save()
        del request.session['fp_user']
        return redirect('login')
    return render(request,'new_pass.html')