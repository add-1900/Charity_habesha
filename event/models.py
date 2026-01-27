from django.db import models

class Event(models.Model):
    image = models.ImageField(upload_to='event_img')
    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=255)

    def __str__(self):
        return self.title
    
# class Team(models.Model):
#     image = models.ImageField(upload_to='team_img')
#     name = models.CharField(max_length=255)
#     department = models.CharField(max_length=255)


class Achievement(models.Model):
    achievement_img = models.ImageField(upload_to="achievements_img", blank=True, null=True)
    achievement = models.CharField(max_length=100, null=True)
    recognition_img = models.ImageField(upload_to='achievements_img',  blank=True, null=True)


