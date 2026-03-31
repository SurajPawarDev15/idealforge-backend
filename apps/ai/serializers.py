from rest_framework import serializers
from .models import IdeaSuggestion, FeedbackSentiment, ProjectInsight, AIUsage


class IdeaSuggestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = IdeaSuggestion
        fields = [
            'id', 'idea', 'suggested_title', 'suggested_description',
            'suggested_tags', 'quality_score', 'is_duplicate_risk',
            'similar_ideas', 'generated_at'
        ]
        read_only_fields = ['id', 'generated_at']


class FeedbackSentimentSerializer(serializers.ModelSerializer):
    sentiment_display = serializers.CharField(source='get_sentiment_display', read_only=True)
    
    class Meta:
        model = FeedbackSentiment
        fields = [
            'id', 'feedback', 'sentiment', 'sentiment_display',
            'confidence_score', 'emotion', 'key_phrases',
            'analyzed_at'
        ]
        read_only_fields = ['id', 'analyzed_at']


class ProjectInsightSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectInsight
        fields = [
            'id', 'project', 'total_ideas', 'avg_idea_quality',
            'sentiment_distribution', 'trending_topics', 'recommendations',
            'generated_at', 'updated_at'
        ]
        read_only_fields = ['id', 'generated_at', 'updated_at']


class AIUsageSerializer(serializers.ModelSerializer):
    feature_display = serializers.CharField(source='get_feature_display', read_only=True)
    
    class Meta:
        model = AIUsage
        fields = ['id', 'user', 'feature', 'feature_display', 'tokens_used', 'cost_usd', 'status', 'created_at']
        read_only_fields = ['id', 'created_at']


class IdeaSuggestionRequestSerializer(serializers.Serializer):
    """Request serializer for generating idea suggestions"""
    title = serializers.CharField(max_length=255)
    description = serializers.CharField()
    
    def validate_title(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Title must be at least 5 characters")
        return value
    
    def validate_description(self, value):
        if len(value.strip()) < 10:
            raise serializers.ValidationError("Description must be at least 10 characters")
        return value


class FeedbackAnalysisRequestSerializer(serializers.Serializer):
    """Request serializer for analyzing feedback sentiment"""
    comment = serializers.CharField()
    rating = serializers.IntegerField(min_value=1, max_value=5)
    
    def validate_comment(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Comment must be at least 5 characters")
        return value
