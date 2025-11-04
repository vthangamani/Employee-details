from django.contrib import admin
from .models import Employee

# Register your model here
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'emp_code', 'mobile', 'position')
