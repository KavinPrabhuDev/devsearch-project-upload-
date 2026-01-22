from django.shortcuts import render, redirect
from .models import ProjectObj, tag
from .forms import Projectforms
# Create your views here.


def projects(request):

    variable = ProjectObj.objects.all()

    context = {"projects":variable}
    return render(request,'projects/projects.html',context)


def singleproject(request,pk):
 
    P = ProjectObj.objects.get(id=pk)
 
           
    return render(request,'projects/singleproject.html',{"project" : P})


def createproject(request):
    form = Projectforms()

    if request.method == "POST":
        form = Projectforms(request.POST,request.FILES)
        if form.is_valid():
            form.save()
        return redirect('projects')

    context = {"forms":form}
    return render(request,'projects/create_project.html',context)




def updateproject(request,pk):
     UP   =  ProjectObj.objects.get(id=pk)
 
     form = Projectforms(instance=UP)
   
     if request.method == "POST":
        form = Projectforms(request.POST,request.FILES,instance = UP)
        if form.is_valid:
            form.save()
        return redirect('projects')

     context = {"forms":form}
     return render(request,'projects/create_project.html',context)


def deleteproject(request,pk):
    
     DP =  ProjectObj.objects.get(id=pk)
     context = {"Output":DP}
    #  O = Projectforms(instance = DP)
     if request.method == "POST":
      
         DP.delete()
         return redirect('projects')   
     
     
     return render(request,'projects/deleteproject.html',context)








# def singleproject(request,pk):
#     return render(request,'projects/singleproject.html')












# Project_List = [
#     {"id":1, "name":"Kavin","age":20},
#     {"id":2, "name":"Prabhu","age":21},
#     {"id":3, "name":"Sakthivel","age":50}
# ]
    
# def list(request):
#     context = {"pro":Project_List}
#     return render(request,'projects.html',context)

