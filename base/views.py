from django.shortcuts import render,redirect
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    #data = Todo.objects.all()
    data = Todo.objects.filter(completed=False,deleted=False,host=request.user)#
    if request.method == 'POST':
        s = request.POST['s']
        b = Todo.objects.filter(
            (Q(title__icontains=s)|Q(desc__icontains=s)&Q(host=request.user))
        )
    else:
        b = Todo.objects.filter(host=request.user)
    return render(request,'home.html',{'data':b})

@login_required
def add(request):
    if request.method == 'POST':
        #Fetch the data
        print(request.POST)#Querydict
        a = request.POST['title']
        b = request.POST['desc']
        #create
        Todo.objects.create(
            title = a,
            desc = b,
        )
    
    # a = todo.objects.all()
    return render(request,'add.html')

def update(request,pk):
    data = Todo.objects.get(id=pk)
    if request.method == 'POST':
        a = request.POST['title']
        b = request.POST['desc']
        data.title = a
        data.desc = b
        data.save()
        return redirect('home')
    return render(request,'update.html')

def delete(request,pk):
    data = Todo.objects.get(id=pk)
    data.deleted=True
    data.save()
    return redirect('trash')

def permanent_delete(request, pk):
    if request.method == 'POST':
        data = Todo.objects.get(id=pk)
        data.delete()
    return redirect('trash')

def delete_all_trash(request):
    if request.method == 'POST':
        Todo.objects.filter(deleted=True).delete()
    return redirect('trash')

def restore_all_trash(request):
    if request.method == 'POST':
        Todo.objects.filter(deleted=True).update(deleted=False)
    return redirect('completed_list')

@login_required
def completed(request,pk):
    if request.method == 'POST':
        data = Todo.objects.get(id=pk)
        data.completed = True
        data.save()
        print(data.id)
    return redirect('completed_list')
    #return render(request,'completed.html')

def completed_list(request):
    data = Todo.objects.filter(completed=True, deleted = False)
    print(data.count())
    return render(request,'completed.html',{'data':data})

@login_required
def trash(request):
    data = Todo.objects.filter(deleted=True)
    return render(request,'trash.html',{'data':data})

def restore(request,pk):
    if request.method =='POST':
        data = Todo.objects.get(id=pk)
        data.deleted = False
        data.save()
    
    if data.completed:
        return redirect('completed_list')
    else:
        return redirect('home')

@login_required
def about(request):
    return render(request,'about.html')

@login_required
def profile(request):
    return render(request,'profile.html')

@login_required
def logout(request):
    return redirect('login')