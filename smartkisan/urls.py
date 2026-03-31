"""
URL configuration for smartkisan project.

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
from django.urls import path
from finance import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_page, name='login_page'),
    path('register/', views.register, name='register'),
    path('show_credentials/', views.show_credentials, name='show_credentials'),
    path('home/', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add_income/', views.add_income, name='add_income'),
    path('add_expense/', views.add_expense, name='add_expense'),
    path('update_expense/<int:id>/', views.update_expense, name='update_expense'),
    path('update_income/<int:id>/', views.update_income, name='update_income'),
    path('delete_expense/<int:id>/', views.delete_expense, name='delete_expense'),
    path('delete_income/<int:id>/', views.delete_income, name='delete_income'),
    path('logout/', views.logout, name='logout'),
    path('reports/', views.reports, name='reports'),
    path('sponsor/', views.sponsor, name="sponsor"),

]
