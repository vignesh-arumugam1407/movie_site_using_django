from django.db import models
from django.contrib.auth.models import User
import datetime

import os

# Create your models here.

def getfilename(request,filename):
    now_time = datetime.datetime.now().strftime('%Y-%M-%D  %H:%M:%S')
    new_filename='%s%s' %(now_time,filename)
    return os.path.join('uploads',new_filename)

class Geners(models.Model):
    name=models.CharField(max_length=100,null=False,blank=False)
    poster=models.ImageField(upload_to=getfilename,null=True,blank=True)
    description=models.CharField(max_length=100,null=False,blank=False)
    rating=models.IntegerField(null=False,blank=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Movie(models.Model):
    geners=models.ForeignKey(Geners,on_delete=models.CASCADE)
    name=models.CharField(max_length=100,null=False,blank=False)
    actor=models.CharField(max_length=100,null=False,blank=False)
    poster=models.ImageField(upload_to=getfilename,null=True,blank=True)
    director=models.CharField(max_length=100,null=False,blank=False)
    producer=models.CharField(max_length=100,null=False,blank=False)
    rating=models.IntegerField(null=False,blank=False)
    trending=models.BooleanField(default=False,help_text="0-default 1-Trending")
    release_date=models.IntegerField(null=False,blank=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    