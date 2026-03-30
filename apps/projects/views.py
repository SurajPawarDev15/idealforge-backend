from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .models import Project
from .serializers import ProjectSerializer


@extend_schema(
    description='Manage unique projects for the authenticated user',
    tags=['Projects'],
)
class ProjectViewSet(viewsets.ModelViewSet):
    """
    API endpoint for managing unique projects.
    
    - **GET** `/api/projects/` - List user's projects
    - **POST** `/api/projects/` - Create a new project (name must be unique)
    - **GET** `/api/projects/{id}/` - Retrieve a specific project
    - **PUT** `/api/projects/{id}/` - Update a project
    - **DELETE** `/api/projects/{id}/` - Delete a project
    
    Authentication: JWT Bearer token required.
    """
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        # restrict to current user projects only
        return Project.objects.filter(owner=self.request.user)
