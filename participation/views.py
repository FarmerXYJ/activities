from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Salesperson, Activity, Join
from .forms import SalespersonForm,ActivityForm,JoinForm

def activity_list(request):
    return render(request, 'participation/activity_list.html')

# 其余 6 个先给占位，之后再逐步实现
def salesperson_list(request):       return render(request, 'participation/base.html')
def salesperson_create(request):
    if request.method=='POST':
        form=SalespersonForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'业务员添加成功')
            return redirect('participation:salesperson_list')
    else:
        form=SalespersonForm()
    return render(request,'participation/salesperson_form.html',{'form': form})


def activity_create(request):
    if request.method=='POST':
        form=ActivityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'活动添加成功')
            return redirect('participation:activity_list')
    else:
        form=ActivityForm()
    return render(request,'participation/activity_form.html',{'form': form})

def salesperson_update(request):     return render(request, 'participation/base.html')
def activity_update(request):        return render(request, 'participation/base.html')
def salesperson_disable(request):    return render(request, 'participation/base.html')



def join_list(request):
    joins = Join.objects.select_related('salesperson', 'activity').all()
    return render(request, 'participation/join_list.html', {'joins': joins})


def join_create(request):
    if request.method == 'POST':
        form = JoinForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '参与记录添加成功')
            return redirect('participation:join_list')
    else:
        form = JoinForm()
    return render(request, 'participation/join_form.html', {'form': form})
