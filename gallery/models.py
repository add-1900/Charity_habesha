from django.db import models
from django.contrib.auth.models import User
class Category(models.Model):
    name = models.CharField(max_length=255)

    class Meta():
        verbose_name_plural = ('Categories')
        ordering = ('name',)

    def __str__(self):
        return self.name
    
class Gallery(models.Model):
    category = models.ForeignKey(Category, related_name='galleries', on_delete=models.CASCADE)
    caption = models.CharField(max_length=100)
    media_file = models.FileField(upload_to='gallery_img')
    created_by = models.ForeignKey(User, related_name='galleries', on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)

    def is_image(self):
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', 'webp', '.jfif']
        return any(self.media_file.name.lower().endswith(ext) for ext in image_extensions)
    
    def is_video(self):
        video_extensions = ['.mp4', '.webm']
        return any(self.media_file.name.lower().endswith(ext) for ext in video_extensions)
    
    class Meta():
        verbose_name_plural = ('Galleries')

    def __str__(self):
        return self.caption