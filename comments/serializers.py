from rest_framework import serializers
from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ("id", "issue", "description", "author", "created_time")
        read_only_fields = ("id", "author", "created_time", "issue")
