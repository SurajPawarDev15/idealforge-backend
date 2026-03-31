from django.db import models
from django.conf import settings
from apps.ideas.models import Idea
from apps.feedback.models import Feedback
from apps.projects.models import Project

User = settings.AUTH_USER_MODEL


class IdeaSuggestion(models.Model):
    """Store AI-generated suggestions for ideas"""
    idea = models.OneToOneField(Idea, on_delete=models.CASCADE, related_name='ai_suggestion')
    suggested_title = models.CharField(max_length=255, blank=True)
    suggested_description = models.TextField(blank=True)
    suggested_tags = models.JSONField(default=list)  # List of auto-generated tags
    quality_score = models.FloatField(default=0.0, help_text='0-100 quality score')
    is_duplicate_risk = models.BooleanField(default=False)
    similar_ideas = models.JSONField(default=list, help_text='IDs of similar ideas')
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI Suggestion for: {self.idea.title}"

    class Meta:
        ordering = ['-generated_at']


class FeedbackSentiment(models.Model):
    """Store AI sentiment analysis of feedback"""
    feedback = models.OneToOneField(Feedback, on_delete=models.CASCADE, related_name='sentiment_analysis')
    
    SENTIMENT_CHOICES = [
        ('positive', 'Positive 😊'),
        ('neutral', 'Neutral 😐'),
        ('negative', 'Negative 😞'),
    ]
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES)
    confidence_score = models.FloatField(default=0.0, help_text='0-1 confidence')
    emotion = models.CharField(max_length=100, blank=True, help_text='Detected emotion (enthusiasm, concern, etc.)')
    key_phrases = models.JSONField(default=list)  # Important phrases extracted
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sentiment.upper()} Feedback for: {self.feedback.idea.title}"

    class Meta:
        ordering = ['-analyzed_at']


class ProjectInsight(models.Model):
    """Store AI-generated insights about projects"""
    project = models.OneToOneField(Project, on_delete=models.CASCADE, related_name='ai_insight')
    
    total_ideas = models.IntegerField(default=0)
    avg_idea_quality = models.FloatField(default=0.0)
    sentiment_distribution = models.JSONField(default=dict)  # {positive: 0.5, neutral: 0.3, negative: 0.2}
    trending_topics = models.JSONField(default=list)  # Top tags/themes
    recommendations = models.TextField(blank=True)  # Natural language recommendations
    generated_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Insights for: {self.project.name}"

    class Meta:
        ordering = ['-updated_at']


class AIUsage(models.Model):
    """Track AI API usage for monitoring and billing"""
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    FEATURE_CHOICES = [
        ('suggestion', 'Idea Suggestion'),
        ('sentiment', 'Sentiment Analysis'),
        ('tagging', 'Auto-Tagging'),
        ('search', 'Semantic Search'),
        ('insight', 'Project Insight'),
    ]
    feature = models.CharField(max_length=50, choices=FEATURE_CHOICES)
    tokens_used = models.IntegerField(default=0)
    cost_usd = models.DecimalField(max_digits=10, decimal_places=4, default=0.0)
    status = models.CharField(max_length=20, default='success')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.feature} - {self.tokens_used} tokens"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'AI Usage'
