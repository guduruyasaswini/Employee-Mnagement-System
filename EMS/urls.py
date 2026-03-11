"""
URL configuration for EMS project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('base/', views.baseview),
    path('home/', views.homeview),
    path('hr/', views.hrview),
    path('emp/', views.empview),
    path('accounts/', include('django.contrib.auth.urls')),
    path('employee/', views.employeeview),
    path('dataemp/', views.dataempview),    
    path('thanks/', views.thanksview),
    path('delete/<int:id>/', views.deleteview),
    path('update/<int:id>/', views.updateview),
    path('getdata/', views.getdataview),
    path('jobopening/', views.jobopeningview),
    path('jobdata/', views.jobdataview),
    path('calendar/',views.calendarview),
    path('calendardata/',views.calendardataview),
    path('list/',views.LatestnewsView.as_view() ,name='list'),
    path('detail/<int:pk>/',views.LatestnewsDetailView.as_view(),name='v'),
    path('create/',views.LatestnewsCreateView.as_view()),
    path('lupdate/<int:pk>/',views.LatestnewsUpdateView.as_view()), 
    path('sdelete/<int:pk>/',views.LatestnewsDeleteView.as_view()), 
    

    

  
 
]
   
   
