from django.forms import ModelForm
from django import forms
from .models import ProjectObj

class Projectforms(ModelForm):
    class Meta:
        model = ProjectObj
        fields = '__all__'
        widgets = {
            'tags': forms.CheckboxSelectMultiple()
        }
    
    def __init__(self, *args, **kwargs):
        super(Projectforms, self).__init__(*args, **kwargs)
      
        for name, field in self.fields.items():
            field.widget.attrs.update({'class':'input'})


        # self.fields['title'].widget.attrs.update({'class':'input','placeholder':'Add title'})