from rest_framework import serializers
from projects.models import Contributor
from .models import Issue


class IssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = (
            "id",
            "project",
            "title",
            "description",
            "priority",
            "tag",
            "status",
            "author",
            "assignee",
            "created_time",
        )
        read_only_fields = ("id", "author", "created_time", "project")

    def validate_assignee(self, value):
        if value is None:
            return value

        project = self.context["project"]
        if not Contributor.objects.filter(project=project, user=value).exists():
            raise serializers.ValidationError(
                "L'assignee doit être un contributeur du projet."
            )
        return value
