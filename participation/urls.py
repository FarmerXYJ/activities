from django.urls import path
from . import views

app_name = 'participation'   # ← 命名空间，对应模板里的 participation:xxx

urlpatterns = [
    path('activities/',           views.activity_list,       name='activity_list'),
    path('salespersons/',         views.salesperson_list,    name='salesperson_list'),
    path('salespersons/create/',  views.salesperson_create,  name='salesperson_create'),
    path('salespersons/import/', views.salesperson_import, name='salesperson_import'),
    path('activities/create/',    views.activity_create,     name='activity_create'),
    path('activities/<int:pk>/delete/', views.activity_delete, name='activity_delete'),
    path('salespersons/disable/', views.salesperson_disable, name='salesperson_disable'),
    path('joins/',        views.join_list,   name='join_list'),
    path('joins/create/', views.join_create, name='join_create'),
    path('', views.activity_list, name='index'),
    path('activities/<int:pk>/update/',    views.activity_update,     name='activity_update'),
    path('salespersons/<str:pk>/update/',  views.salesperson_update,  name='salesperson_update'),

]
