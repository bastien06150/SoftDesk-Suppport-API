from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import Contributor, Project


class IsProjectContributor(BasePermission):
    def has_object_permission(self, request, view, obj):
        # Project
        if isinstance(obj, Project):
            project = obj
        # Issue (a un champ .project)
        elif hasattr(obj, "project"):
            project = obj.project
        # Comment (a un champ .issue, et issue a .project)
        elif hasattr(obj, "issue"):
            project = obj.issue.project
        else:
            return False

        return Contributor.objects.filter(project=project, user=request.user).exists()


class IsAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return getattr(obj, "author", None) == request.user
