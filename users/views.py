from django.shortcuts import render
from .models import Profile
# Create your views here.
def profiles(request):
    profiles = Profile.objects.all()
    context = {'profiles':profiles}
    return render(request,'users/profile.html',context)

def userprofile(request, pk):
    profile = Profile.objects.get(id=pk)
    topskill = profile.skill_set.exclude(description__exact="")
    otherskill = profile.skill_set.filter(description="")



    context = {'profile':profile,'topskill':topskill,'otherskill':otherskill}
    return render(request,'users/user-profile.html',context)