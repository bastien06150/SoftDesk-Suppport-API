from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.exceptions import NotFound
from projects.models import Project, Contributor
from issues.models import Issue
from .models import Comment
from .serializers import CommentSerializer
from projects.permissions import IsProjectContributor, IsAuthorOrReadOnly


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [
        permissions.IsAuthenticated,
        IsProjectContributor,
        IsAuthorOrReadOnly,
    ]

    def get_project_and_issue(self):
        try:
            project = Project.objects.get(pk=self.kwargs["project_id"])
        except Project.DoesNotExist:
            raise NotFound("Projet introuvable.")

        if not Contributor.objects.filter(
            project=project, user=self.request.user
        ).exists():
            raise NotFound("Projet introuvable.")

        try:
            issue = Issue.objects.get(pk=self.kwargs["issue_id"], project=project)
        except Issue.DoesNotExist:
            raise NotFound("Issue introuvable.")
        return project, issue

    def get_queryset(self):
        _, issue = self.get_project_and_issue()
        return Comment.objects.filter(issue=issue)

    def perform_create(self, serializer):
        _, issue = self.get_project_and_issue()
        serializer.save(issue=issue, author=self.request.user)
