# employee_management_system/employees_app/admin.py

from django.contrib import admin
from .models import Department, Company, MasterData, Employee # Import your models

# Register your models here so they appear in the Django admin panel
admin.site.register(Department)
admin.site.register(Company)
admin.site.register(MasterData)

# You can also customize how models appear in the admin
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'designation', 'department', 'company', 'is_active')
    list_filter = ('is_active', 'designation__value', 'department__name', 'company__name', 'gender__value', 'employee_type__value')
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    raw_id_fields = ('user',) # Useful if you have many users, allows searching by ID
    fieldsets = (
        (None, {
            'fields': ('user', ('first_name', 'last_name'), 'email', 'phone_number', 'address', 'date_of_birth')
        }),
        ('Employment Details', {
            'fields': ('department', 'company', 'designation', 'employee_type', 'date_of_joining', 'salary', 'is_active')
        }),
        ('Personal Details', {
            'fields': ('gender', 'marital_status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',), # Makes these fields collapsible
        }),
    )
    readonly_fields = ('created_at', 'updated_at') # Make these fields read-only in admin