from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Project, Contributor
from .serializers import ProjectSerializer, ContributorSerializer
from .permissions import IsProjectContributor


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # on revoie que les projects ou l'utilisateur est contrubuteur
        return Project.objects.filter(contributors__user=self.request.user).distinct()

    def perform_create(self, serializer):
        # le créateur devient author et contributeur directement
        project = serializer.save(author=self.request.user)
        Contributor.objects.get_or_create(user=self.request.user, project=project)


def get_permissions(self):
    # lecture/list = déjà filtré par get_queryset
    if self.action in ["retrieve", "update", "partial_update", "destroy"]:
        return [permissions.IsAuthenticated(), IsProjectContributor()]
    return super().get_permissions()


class ContributorViewSet(viewsets.ModelViewSet):
    serializer_class = ContributorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # contributeurs visibles seulement si tu es contributeur du projet
        return Contributor.objects.filter(
            project__contributors__user=self.request.user
        ).distinct()

    def perform_create(self, serializer):
        contributor = serializer.save()
