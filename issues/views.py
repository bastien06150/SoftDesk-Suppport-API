from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.exceptions import NotFound
from projects.models import Project, Contributor
from .models import Issue
from .serializers import IssueSerializer
from projects.permissions import IsProjectContributor, IsAuthorOrReadOnly


class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    permission_classes = [
        permissions.IsAuthenticated,
        IsProjectContributor,
        IsAuthorOrReadOnly,
    ]

    def get_project(self):
        try:
            project = Project.objects.get(pk=self.kwargs["project_id"])
        except Project.DoesNotExist:
            raise NotFound("Projet introuvable.")

        if not Contributor.objects.filter(
            project=project, user=self.request.user
        ).exists():
            raise NotFound("Projet introuvable.")  # évite de leak l'existence
        return project

    def get_queryset(self):
        project = self.get_project()
        return Issue.objects.filter(project=project)

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["project"] = self.get_project()
        return ctx

    def perform_create(self, serializer):
        project = self.get_project()
        serializer.save(project=project, author=self.request.user)
