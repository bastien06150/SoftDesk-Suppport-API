from django.db import models
import uuid
from django.conf import settings
from django.db import models
from issues.models import Issue


class Comment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name="comments")
    description = models.TextField()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="authored_comments",
    )

    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)
