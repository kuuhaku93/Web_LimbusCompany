from django.db import models

class User(models.Model):
    UserName=models.CharField(max_length=100,null=False,blank=False)
    PassWord=models.CharField(max_length=20,null=False,blank=False)
    Name=models.CharField(max_length=100,null=False,blank=False)
    Email=models.EmailField(null=False,blank=False)
    DateBirth=models.DateField(null=False,blank=0)
    Address=models.TextField(null=False,max_length=100)
    Phone=models.TextField(null=False,default=0,blank=0,max_length=13)
    Status=models.BooleanField(default=True,null=False,blank=False)
    def __str__(self):
        return self.UserName

class Blog(models.Model):
    Title=models.CharField(max_length=100,null=False,blank=False)
    Caption=models.CharField(max_length=500,null=False,blank=False)
    Content=models.CharField(max_length=1000,null=False,blank=False)
    CreaterID=models.ForeignKey(User, on_delete=models.CASCADE)
    Status=models.BooleanField(default=True,null=False,blank=False)
    def __str__(self):
        return self.Title




