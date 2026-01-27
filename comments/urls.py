from django.urls import path
from .views import CommentViewSet

comment_list = CommentViewSet.as_view({"get": "list", "post": "create"})
comment_detail = CommentViewSet.as_view(
    {"get": "retrieve", "patch": "partial_update", "delete": "destroy"}
)

urlpatterns = [
    path("projects/<int:project_id>/issues/<int:issue_id>/comments/", comment_list),
    path(
        "projects/<int:project_id>/issues/<int:issue_id>/comments/<uuid:pk>/",
        comment_detail,
    ),
]
