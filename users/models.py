from django.db import models
from django.contrib.auth.models import User
import uuid
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null = True, blank = True)
    name = models.CharField(max_length=200, blank = True, null = True )
    username = models.CharField(max_length=200, blank = True, null = True )
    location = models.CharField(max_length=200, blank = True, null = True )
    Email = models.EmailField(max_length=500, blank = True, null = True)
    short_intro = models.CharField(max_length=200, blank = True, null = True )
    bio = models.TextField(blank = True, null = True)
    profile_image = models.ImageField(blank = True, null = True, upload_to='profiles/',default = "profiles/user-default.png")
    social_github = models.CharField(max_length=200, blank = True, null = True )
    social_twitter = models.CharField(max_length=200, blank = True, null = True )
    social_linkedin = models.CharField(max_length=200, blank = True, null = True )
    social_instagram = models.CharField(max_length=200, blank = True, null = True )
    social_website = models.CharField(max_length=200, blank = True, null = True )
    created=models.DateTimeField(auto_now_add=True)
    id=models.UUIDField(default=uuid.uuid4,unique=True,primary_key=True,editable=False)


    def __str__(self):
        return self.user.username
    

class Skill(models.Model):
        owner = models.ForeignKey(Profile,on_delete=models.CASCADE,null = True, blank = True)
        name = models.CharField(max_length=200, blank = True, null = True )
        description = models.TextField(null = True, blank = True)
        created=models.DateTimeField(auto_now_add=True)
        id=models.UUIDField(default=uuid.uuid4,unique=True,primary_key=True,editable=False)

    

        def __str__(self):
          return self.name
        


@receiver(post_save, sender=User)
def createprofile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(
            user=instance,
            username=instance.username,
            Email=instance.email,
            name=instance.first_name
        )

def deleteuser(sender,instance,**kwargs):
     user = instance.user
     user.delete()
    
     
# def profileupdated(sender, instance, created, **kwargs):
#      print("Profile Saved!")
#      print("instance", instance )
#      print("sender" ,sender )
#      print("created", created)
#      print(kwargs)




# def deleteprofile(sender,instance,**kwargs):
#      print(instance,"is changed")
    
# post_save.connect(createprofile,sender=Profile)
# post_delete.connect(deleteuser,sender=Profile)