from django.urls import path

from app import views

urlpatterns = [
   
    path('',views.home,name='home'),
    path('employee/<int:pk>', views.employeedetails,name='employee_details'),
]
