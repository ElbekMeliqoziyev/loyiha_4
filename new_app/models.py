from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=250)
    desc = models.TextField()
    image = models.FileField(upload_to='images')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title  