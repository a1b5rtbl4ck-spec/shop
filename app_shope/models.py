from django.db import models

class SpecialOffer(models.Model):
    image = models.ImageField(upload_to='offers/')
    link = models.URLField()
    location = models.CharField(max_length=255)
    datetime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.location