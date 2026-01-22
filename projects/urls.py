from django.contrib import admin
from django.urls import path
from . import views
from django.shortcuts import render




urlpatterns = [
        # path('',views.projects),
        path('projects/',views.projects,name="projects"),
        path('projects/<str:pk>',views.singleproject,name = "singleproject"),
        path('create_project/',views.createproject, name = "create_project"),
        path('update_project/<str:pk>',views.updateproject, name = "update_projects"),
        path('delete_project/<str:pk>',views.deleteproject,name = "delete_projects"),
        

]


