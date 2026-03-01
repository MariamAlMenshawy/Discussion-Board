from django.db import models   #import models from Django to create database tables
from django.contrib.auth.models import User   #import built-in User model
from django.utils.text import Truncator
# Create your models here.

class Board(models.Model):
    name = models.CharField(max_length=50,unique=True)
    description = models.CharField(max_length=150)
    
    def __str__(self):   #This method return the board name
        return self.name
    
    def get_posts_count(self):   #نرجع عدد البوست الموجودة داخل البورد
        return Post.objects.filter(topic__board=self).count()
    
    def get_last_post(self):   # ترجع اخر بوست اضاف
        return Post.objects.filter(topic__board=self).order_by('-created_dt').first()

class Topic(models.Model):
    subject = models.CharField(max_length=255)
    board = models.ForeignKey(Board,related_name='topics',on_delete=models.CASCADE)  #لو البورد اتحذف كل التوبيك اللي تحت البورد هتتحذف
    created_by = models.ForeignKey(User,related_name='topics',on_delete=models.CASCADE)  #لو المستخدم اتحذف،التوبيك بتاع المستخدم تتحذف
    created_dt = models.DateTimeField(auto_now_add=True)
    views = models.PositiveIntegerField(default=0)
    updated_by = models.ForeignKey(User,null= True,related_name='+',on_delete=models.CASCADE)
    updated_dt = models.DateTimeField(null=True)
    
    def __str__(self):
        return self.subject
    
   

class Post(models.Model):
    message = models.TextField(max_length=4000)
    topic = models.ForeignKey(Topic,related_name='posts',on_delete=models.CASCADE)   #لو التوبيك اتحذف البوست هيتحذف
    created_by = models.ForeignKey(User,related_name='posts',on_delete=models.CASCADE)  #لو المستخدم اتحذف كل البوستات بتاعت المستخدم هتتحذف 
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User,null= True,related_name='+',on_delete=models.CASCADE)
    updated_dt = models.DateTimeField(null=True)
    def __str__(self):
        truncator_message = Truncator(self.message)
        return truncator_message.chars(30)