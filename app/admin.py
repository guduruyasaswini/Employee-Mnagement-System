from django.contrib import admin
from .models import Employee
from .models import JobOpening
from .models import Calendar
from .models import Latestnews





# Register your models here.
  
admin.site.register(Employee)
admin.site.register(JobOpening)
admin.site.register(Calendar)
admin.site.register(Latestnews)




