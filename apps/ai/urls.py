from django.urls import path
from .views import AIViewSet

ai_view = AIViewSet.as_view({
    'post': 'suggest_idea',
})

urlpatterns = [
    path('suggest-idea/', AIViewSet.as_view({'post': 'suggest_idea'}), name='suggest-idea'),
    path('analyze-feedback/', AIViewSet.as_view({'post': 'analyze_feedback'}), name='analyze-feedback'),
    path('project-insight/', AIViewSet.as_view({'post': 'project_insight'}), name='project-insight'),
    path('idea-suggestion/', AIViewSet.as_view({'get': 'get_idea_suggestion'}), name='get-idea-suggestion'),
    path('feedback-sentiment/', AIViewSet.as_view({'get': 'get_feedback_sentiment'}), name='get-feedback-sentiment'),
    path('usage-stats/', AIViewSet.as_view({'get': 'usage_stats'}), name='usage-stats'),
]
