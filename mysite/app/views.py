from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, request
from app.models import Employee
# Create your views here.
def home(request):
    employee=Employee.objects.all()
    context={
        'employee':employee
    }
    return render(request,'home.html',context)

def employeedetails(request,pk):
    employee=get_object_or_404(Employee,pk=pk)
    context={
        'employee':employee
    }
    return render(request,'employee.html',context)
