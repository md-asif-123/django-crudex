from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.employee_login, name="employee_login"),
    path('register/', views.employee_reg, name="employee_reg"),
    path('employee-list/', views.employee_list, name="employee_list"),
    path('employee-create/', views.employee_create, name="employee_create"),
    path('employee-edit/<int:id>/', views.employee_edit, name="employee_edit"),
    path('employee-delete/<int:id>/', views.employee_delete, name="employee_delete"),
    path('employee-edit-save/<int:id>/', views.employee_edit_save, name="employee_edit_save"),
    path('employee-home/', views.employee_home, name="employee_home"),
    path('employee-login-submit/', views.employee_login_submit, name="employee_login_submit"),
    
]