from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy

from app.forms import EmployeeRegForm, JobOpeningForm,CalendarForm
from app.models import  Employee, JobOpening,Calendar,Latestnews
import csv
from django.views.generic import TemplateView,ListView,DetailView,CreateView,UpdateView,DeleteView





# Create your views here.

def baseview(request):
    return render(request, 'app/base.html')


def homeview(request):

    return render(request, 'app/home.html')

@login_required
def hrview(request):
    return render(request, 'app/hr.html')

def empview(request):
    return render(request, 'app/emp.html')
 
def employeeview(request):
    form=EmployeeRegForm()
    if request.method=='POST':
        form=EmployeeRegForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/thanks/')
			
    return render(request, 'app/employee.html', {'f': form})
     

def dataempview(request):
	data=Employee.objects.all()
	return render(request, 'app/dataemp.html', {'data': data})

def thanksview(request):
    return render(request, 'app/hr.html')

def deleteview(request,id):
    data=Employee.objects.get(id=id)
    data.delete()
    return redirect('/hr')

def updateview(request,id):
    data=Employee.objects.get(id=id)
    if request.method=='POST':
        form=EmployeeRegForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('/dataemp/')
    return render(request, 'app/empupdate.html', {'f': data})



def getdataview (request):
    response=HttpResponse(content_type='text/csv')
    response['Content-Disposition']='attachment; filename="dataemp.csv"'
    emp=Employee.objects.all()

    writer=csv.writer(response)
    writer.writerow(['Emp Full Name', 'Emp ID', 'Designation', 'Department', 'Annual_ctc', 'Experience', 'Date_of_joining'])

    for i in emp:
        writer.writerow([i.emp_full_name, i.emp_id, i.Designation, i.Department, i.Annual_ctc, i.Experience, i.Date_of_joining])
    return response


def jobopeningview(request):
    form = JobOpeningForm()
    if request.method == 'POST':
        form = JobOpeningForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/thanks/')
			
    return render(request, 'app/jobopening.html', {'f': form})


def jobdataview(request):
	data=JobOpening.objects.all()
	return render(request, 'app/jobdata.html', {'data': data})

def calendarview(request):
    form = CalendarForm()
    if request.method == 'POST':
        form = CalendarForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/thanks/')
			
    return render(request, 'app/calendar.html', {'f': form})


def calendardataview(request):
	data=Calendar.objects.all()
	return render(request, 'app/calendardata.html', {'data': data})

class LatestnewsView(ListView):
     model=Latestnews

class LatestnewsDetailView(DetailView):
     model=Latestnews 

    
class LatestnewsCreateView(CreateView):
     model=Latestnews 
     fields='__all__'

class LatestnewsUpdateView(UpdateView):
     model=Latestnews 
     fields='__all__'

class LatestnewsDeleteView(DeleteView):
     model=Latestnews 
     success_url=reverse_lazy('list')






          













   
    

   

