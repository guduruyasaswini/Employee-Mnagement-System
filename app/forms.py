from django import forms
from app.models import Employee, JobOpening,Calendar



class EmployeeRegForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

class JobOpeningForm(forms.ModelForm):
    class Meta:
        model = JobOpening
        fields = '__all__'       

class CalendarForm(forms.ModelForm):
    class Meta:
        model = Calendar
        fields = '__all__'


