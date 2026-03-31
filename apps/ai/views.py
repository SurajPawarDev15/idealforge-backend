from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema, OpenApiParameter
from django.shortcuts import get_object_or_404
from django.db.models import Avg, Count

from apps.ideas.models import Idea
from apps.feedback.models import Feedback
from apps.projects.models import Project
from .models import IdeaSuggestion, FeedbackSentiment, ProjectInsight, AIUsage
from .serializers import (
    IdeaSuggestionSerializer,
    FeedbackSentimentSerializer,
    ProjectInsightSerializer,
    AIUsageSerializer,
    IdeaSuggestionRequestSerializer,
    FeedbackAnalysisRequestSerializer,
)
from .services import get_ai_service


@extend_schema(
    description='AI-powered endpoints for idea suggestions, sentiment analysis, and insights',
    tags=['AI Integration'],
)
class AIViewSet(viewsets.ViewSet):
    """
    API endpoints for AI features:
    - Generate idea suggestions
    - Analyze feedback sentiment
    - Get project insights
    """
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'], url_path='suggest-idea')
    def suggest_idea(self, request):
        """
        Generate AI suggestions for an idea.
        Returns improved title, description, tags, and quality score.
        """
        serializer = IdeaSuggestionRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        ai_service = get_ai_service()
        suggestions = ai_service.generate_idea_suggestions(
            title=serializer.validated_data['title'],
            description=serializer.validated_data['description']
        )
        
        # Log AI usage
        AIUsage.objects.create(
            user=request.user,
            feature='suggestion',
            tokens_used=150,  # Approximate
            status='success'
        )
        
        return Response(suggestions, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], url_path='analyze-feedback')
    def analyze_feedback(self, request):
        """
        Analyze sentiment and emotion in feedback.
        Returns sentiment classification and key phrases.
        """
        serializer = FeedbackAnalysisRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        ai_service = get_ai_service()
        analysis = ai_service.analyze_feedback_sentiment(
            comment=serializer.validated_data['comment'],
            rating=serializer.validated_data['rating']
        )
        
        # Log AI usage
        AIUsage.objects.create(
            user=request.user,
            feature='sentiment',
            tokens_used=100,
            status='success'
        )
        
        return Response(analysis, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], url_path='project-insight')
    def project_insight(self, request):
        """
        Generate AI insights for a project.
        Returns trending topics, recommendations, and metrics.
        """
        project_id = request.data.get('project_id')
        if not project_id:
            return Response(
                {'error': 'project_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        project = get_object_or_404(Project, id=project_id, owner=request.user)
        
        # Collect project ideas data
        ideas = project.idea_set.all() if hasattr(project, 'idea_set') else []
        ideas_data = [
            {'title': idea.title, 'category': idea.category}
            for idea in ideas[:10]
        ]
        
        ai_service = get_ai_service()
        insights = ai_service.generate_project_insights(
            project_name=project.name,
            ideas_data=ideas_data
        )
        
        # Store or update insight
        insight, created = ProjectInsight.objects.get_or_create(
            project=project,
            defaults={
                'total_ideas': ideas.count(),
                'recommendations': insights.get('recommendation', ''),
                'trending_topics': insights.get('trending_topics', []),
            }
        )
        
        # Log AI usage
        AIUsage.objects.create(
            user=request.user,
            feature='insight',
            tokens_used=200,
            status='success'
        )
        
        return Response(ProjectInsightSerializer(insight).data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='idea-suggestion')
    def get_idea_suggestion(self, request):
        """Retrieve AI suggestion for a specific idea"""
        idea_id = request.query_params.get('idea_id')
        if not idea_id:
            return Response(
                {'error': 'idea_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        idea = get_object_or_404(Idea, id=idea_id)
        suggestion = get_object_or_404(IdeaSuggestion, idea=idea)
        
        return Response(
            IdeaSuggestionSerializer(suggestion).data,
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'], url_path='feedback-sentiment')
    def get_feedback_sentiment(self, request):
        """Retrieve sentiment analysis for a specific feedback"""
        feedback_id = request.query_params.get('feedback_id')
        if not feedback_id:
            return Response(
                {'error': 'feedback_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        feedback = get_object_or_404(Feedback, id=feedback_id)
        sentiment = get_object_or_404(FeedbackSentiment, feedback=feedback)
        
        return Response(
            FeedbackSentimentSerializer(sentiment).data,
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'], url_path='usage-stats')
    def usage_stats(self, request):
        """Get AI usage statistics for current user"""
        usage_data = AIUsage.objects.filter(user=request.user).values('feature').annotate(
            count=Count('id'),
            total_tokens=Count('tokens_used')
        )
        
        return Response({
            'total_requests': AIUsage.objects.filter(user=request.user).count(),
            'by_feature': list(usage_data),
        }, status=status.HTTP_200_OK)
