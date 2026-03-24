from django import forms
from .models import EmployeeRecord


class EmployeeRecordForm(forms.ModelForm):
    class Meta:
        model = EmployeeRecord
        fields = ('employee_name', 'department', 'bank_account_number', 'annual_salary')
        widgets = {
            'employee_name': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'bank_account_number': forms.TextInput(attrs={'class': 'form-control', 'type': 'password'}),
            'annual_salary': forms.TextInput(attrs={'class': 'form-control', 'type': 'password'}),
        }
