from django.urls import path
from .views import IssueViewSet

issue_list = IssueViewSet.as_view({"get": "list", "post": "create"})
issue_detail = IssueViewSet.as_view(
    {"get": "retrieve", "patch": "partial_update", "delete": "destroy"}
)

urlpatterns = [
    path("projects/<int:project_id>/issues/", issue_list),
    path("projects/<int:project_id>/issues/<int:pk>/", issue_detail),
]
