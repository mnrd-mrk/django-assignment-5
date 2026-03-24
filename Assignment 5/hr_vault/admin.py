from django.contrib import admin
from .models import EmployeeRecord


@admin.register(EmployeeRecord)
class EmployeeRecordAdmin(admin.ModelAdmin):
    list_display = ('employee_name', 'department', 'added_by', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('employee_name', 'department')
    readonly_fields = ('added_by', 'created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('employee_name', 'department')
        }),
        ('Sensitive Information', {
            'fields': ('bank_account_number', 'annual_salary'),
            'description': 'These fields are encrypted in the database.'
        }),
        ('Audit Information', {
            'fields': ('added_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.added_by = request.user
        super().save_model(request, obj, form, change)
