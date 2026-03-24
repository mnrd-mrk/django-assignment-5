from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import EmployeeRecord
from .forms import EmployeeRecordForm


def login_view(request):
    """Custom login page"""
    if request.user.is_authenticated:
        return redirect('hr_vault:employee_list')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('hr_vault:employee_list')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'hr_vault/login.html')


def logout_view(request):
    """Custom logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('hr_vault:login')


@login_required(login_url='hr_vault:login')
def employee_list(request):
    """List all employee records (authenticated users only)"""
    employees = EmployeeRecord.objects.all()
    context = {
        'employees': employees,
    }
    return render(request, 'hr_vault/employee_list.html', context)


@login_required(login_url='hr_vault:login')
def add_employee(request):
    """Add a new employee record (authenticated users only)"""
    if request.method == 'POST':
        form = EmployeeRecordForm(request.POST)
        if form.is_valid():
            employee = form.save(commit=False)
            employee.added_by = request.user
            employee.save()
            messages.success(request, f'Employee {employee.employee_name} added successfully!')
            return redirect('hr_vault:employee_list')
    else:
        form = EmployeeRecordForm()
    
    context = {
        'form': form,
    }
    return render(request, 'hr_vault/add_employee.html', context)
