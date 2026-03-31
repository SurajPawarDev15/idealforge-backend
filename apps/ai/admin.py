from django.contrib import admin
from .models import IdeaSuggestion, FeedbackSentiment, ProjectInsight, AIUsage


@admin.register(IdeaSuggestion)
class IdeaSuggestionAdmin(admin.ModelAdmin):
    list_display = ('idea', 'quality_score', 'is_duplicate_risk', 'generated_at')
    list_filter = ('is_duplicate_risk', 'generated_at')
    search_fields = ('idea__title', 'suggested_title')
    readonly_fields = ('generated_at',)


@admin.register(FeedbackSentiment)
class FeedbackSentimentAdmin(admin.ModelAdmin):
    list_display = ('feedback', 'sentiment', 'confidence_score', 'emotion', 'analyzed_at')
    list_filter = ('sentiment', 'analyzed_at')
    search_fields = ('feedback__comment', 'emotion')
    readonly_fields = ('analyzed_at',)


@admin.register(ProjectInsight)
class ProjectInsightAdmin(admin.ModelAdmin):
    list_display = ('project', 'total_ideas', 'avg_idea_quality', 'updated_at')
    list_filter = ('updated_at',)
    search_fields = ('project__name',)
    readonly_fields = ('generated_at', 'updated_at')


@admin.register(AIUsage)
class AIUsageAdmin(admin.ModelAdmin):
    list_display = ('user', 'feature', 'tokens_used', 'status', 'created_at')
    list_filter = ('feature', 'status', 'created_at')
    search_fields = ('user__username',)
    readonly_fields = ('created_at',)
