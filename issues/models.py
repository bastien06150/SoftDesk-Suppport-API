from django.conf import settings
from django.db import models
from projects.models import Project


class Issue(models.Model):
    PRIORITY_LOW = "LOW"
    PRIORITY_MEDIUM = "MEDIUM"
    PRIORITY_HIGH = "HIGH"
    PRIORITY_CHOICES = [
        (PRIORITY_LOW, "LOW"),
        (PRIORITY_MEDIUM, "MEDIUM"),
        (PRIORITY_HIGH, "HIGH"),
    ]

    TAG_BUG = "BUG"
    TAG_FEATURE = "FEATURE"
    TAG_TASK = "TASK"
    TAG_CHOICES = [
        (TAG_BUG, "BUG"),
        (TAG_FEATURE, "FEATURE"),
        (TAG_TASK, "TASK"),
    ]

    STATUS_TODO = "TODO"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_FINISHED = "FINISHED"
    STATUS_CHOICES = [
        (STATUS_TODO, "TODO"),
        (STATUS_IN_PROGRESS, "IN_PROGRESS"),
        (STATUS_FINISHED, "FINISHED"),
    ]

    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="issues"
    )

    title = models.CharField(max_length=128)
    description = models.TextField(blank=True)

    priority = models.CharField(
        max_length=6, choices=PRIORITY_CHOICES, default=PRIORITY_MEDIUM
    )
    tag = models.CharField(max_length=7, choices=TAG_CHOICES, default=TAG_TASK)
    status = models.CharField(
        max_length=12, choices=STATUS_CHOICES, default=STATUS_TODO
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="authored_issues",
    )

    assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_issues",
    )

    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project_id} - {self.title}"
