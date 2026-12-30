from django.shortcuts import render


def activity_list(request):
    return render(request, 'participation/activity_list.html')

# 其余 6 个先给占位，之后再逐步实现
def salesperson_list(request):       return render(request, 'participation/base.html')
def salesperson_create(request):     return render(request, 'participation/base.html')
def activity_create(request):        return render(request, 'participation/base.html')
def salesperson_update(request):     return render(request, 'participation/base.html')
def activity_update(request):        return render(request, 'participation/base.html')
def salesperson_disable(request):    return render(request, 'participation/base.html')
