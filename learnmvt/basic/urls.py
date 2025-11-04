from django.urls import path
from . import views

urlpatterns = [
    path('', views.employee_list, name='employee_list'),           # Show list
    path('form/', views.employee_form, name='employee_insert'),    # Insert
    path('form/<int:id>/', views.employee_form, name='employee_update'),  # Update
    path('delete/<int:id>/', views.employee_delete, name='employee_delete'),  # Delete
    path('list/', views.employee_list, name='employee_list_alt'),  # Optional alternate route
]
