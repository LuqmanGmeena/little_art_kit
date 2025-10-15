from django.db import models
from django.contrib.auth.models import User

def artwork_upload_path(instance, filename):
    return f"artworks/{instance.created_by_id}/{filename}"

class Artwork(models.Model):
    title = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to=artwork_upload_path)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='artworks')
    created_at = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=True)

    def __str__(self):
        return self.title or f"Artwork {self.pk}"
