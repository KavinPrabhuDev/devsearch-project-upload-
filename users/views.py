from django.shortcuts import render
from .models import Profile
import uuid
# Create your views here.
def profiles(request):
    profiles = Profile.objects.all()
    context = {'profiles':profiles}
    return render(request,'users/profile.html',context)

def userprofile(request, pk):
     try:
        profile = Profile.objects.get(id=uuid.UUID(pk))  # convert string to UUID
     except Profile.DoesNotExist:
        profile = None 
     topskill = profile.skill_set.exclude(description__exact="")
     otherskill = profile.skill_set.filter(description="")



     context = {'profile':profile,'topskill':topskill,'otherskill':otherskill}
     return render(request,'users/user-profile.html',context)