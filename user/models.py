from django.contrib.auth.models import AbstractUser
from django.db import models
from user.utility import UserTypes, MALE
from user.views import video_to_audio


# Create your models here.
class User(AbstractUser):

    username = models.CharField(max_length=150, null=True, blank=True)
    phone = models.CharField(max_length=20,null=True,blank=True)
    email = models.EmailField(null=True, blank=True, unique=True)
    type = models.CharField(max_length=20, choices=UserTypes, default=MALE)
    is_completed = models.BooleanField(default=False)
    #country = models.CharField(max_length=100, null=True, blank=True)
    #city = models.CharField(max_length=100, null=True, blank=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]
    
    
    
class Video(models.Model):
    video = models.FileField(upload_to='videos/',default='path_to_default_video.mp4')  
    V_A=video_to_audio 
    audio =  models.FileField(upload_to='audios/',default="aa")   # not handle 
    script = models.CharField(max_length=150, null=True, blank=True)
    sumScript = models.CharField(max_length=150, null=True, blank=True)
    user = models.ForeignKey('User', on_delete=models.CASCADE)    
    USERNAME_FIELD="video"
