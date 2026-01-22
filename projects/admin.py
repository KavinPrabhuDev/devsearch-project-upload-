from django.contrib import admin
from .models import ProjectObj, Review, tag



# Register your models here.
admin.site.register(ProjectObj)
admin.site.register(Review)
admin.site.register(tag)

