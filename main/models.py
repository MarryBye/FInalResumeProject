from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    
    tags = [
        (1, "Offtop"),
        (2, "Real Life"),
        (3, "Games")
    ]
    
    title = models.CharField(max_length=128)
    description = models.TextField(max_length=2048)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    tag = models.IntegerField(choices=tags, default=1)
    