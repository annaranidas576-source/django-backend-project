"""
URL configuration for rani project.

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
from . import views

urlpatterns = [
    path("", views.base),
    path("", views.home, name='home'),
    path("home.html", views.home),
    path("room1.html", views.room1),
    path("room2.html", views.room2),
    path("room3.html", views.room3),
    path('add/',views.add_recipe,name='add_recipe'),
    path('delete/<int:id>/',views.delete_recipe,name='delete_recipe'),
    path('edit/<int:id>/',views.edit_recipe,name='edit_recipe'),
]

