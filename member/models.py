from django.db import models

class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    member_img = models.ImageField(upload_to="member_img")

    def __str__(self):
        return self.name


class SocialMedia(models.Model):
    platform = models.CharField(max_length=50)  
    url = models.URLField()
    team_member = models.ForeignKey(TeamMember, on_delete=models.CASCADE,related_name="social_links")

    def __str__(self):
        return f"{self.platform} - {self.team_member.name}"
