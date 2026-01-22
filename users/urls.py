from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('profiles',views.profiles,name="profiles"),
    path('profiles/<str:pk>/',views.userprofile,name = "user-profile")
]