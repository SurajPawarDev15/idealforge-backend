from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Idea
from .serializers import IdeaSerializer
from rest_framework.permissions import IsAuthenticated

class IdeaViewSet(viewsets.ModelViewSet):
    queryset = Idea.objects.all()
    serializer_class = IdeaSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)