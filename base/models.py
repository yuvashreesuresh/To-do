from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Todo(models.Model):
    host = models.ForeignKey(User,on_delete=models.CASCADE,default=1)
    title = models.CharField(max_length=100)
    desc = models.CharField()
    completed = models.BooleanField(default=False)
    deleted = models.BooleanField(default=False)
