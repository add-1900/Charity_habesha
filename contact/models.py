from django.db import models

class Donate(models.Model):
    bankName = models.CharField(max_length=255)
    account = models.IntegerField()
    bankLogo = models.ImageField(upload_to='bank_logo', blank=True, null=True)

    def __str__(self):
        return self.bankName


