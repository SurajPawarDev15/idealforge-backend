from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from apps.ideas.models import Idea

User = settings.AUTH_USER_MODEL

class Feedback(models.Model):
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback for {self.idea.title}"