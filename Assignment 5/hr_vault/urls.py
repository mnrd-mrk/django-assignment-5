from django.urls import path
from . import views

app_name = 'hr_vault'

urlpatterns = [
    path('', views.employee_list, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('employees/', views.employee_list, name='employee_list'),
    path('add/', views.add_employee, name='add_employee'),
]
