"""
AI Integration Service - Handles OpenAI and other AI model calls
"""
import json
from decouple import config
from typing import Dict, List, Tuple
import logging

logger = logging.getLogger(__name__)

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False


class AIService:
    """
    Unified AI service for IdeaForge
    - Idea suggestions (title, description, tags)
    - Sentiment analysis on feedback
    - Smart search and recommendations
    """

    def __init__(self):
        self.api_key = config('OPENAI_API_KEY', default=None)
        self.model = config('OPENAI_MODEL', default='gpt-3.5-turbo')
        self.client = None
        
        if HAS_OPENAI and self.api_key:
            self.client = OpenAI(api_key=self.api_key)

    def generate_idea_suggestions(self, title: str, description: str) -> Dict:
        """
        Generate AI suggestions for an idea:
        - Better title variations
        - Enhanced description
        - Auto-tags/topics
        - Quality score
        """
        if not self.client:
            return self._mock_idea_suggestions(title, description)

        prompt = f"""
        Analyze this idea and provide improvements:
        
        Title: {title}
        Description: {description}
        
        Respond with JSON:
        {{
            "suggested_titles": ["title1", "title2", "title3"],
            "enhanced_description": "Improved description",
            "tags": ["tag1", "tag2", "tag3"],
            "quality_score": 85.5,
            "feedback": "Constructive feedback"
        }}
        
        Only return valid JSON, no other text.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500,
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            return self._mock_idea_suggestions(title, description)

    def analyze_feedback_sentiment(self, comment: str, rating: int) -> Dict:
        """
        Analyze sentiment and emotion from feedback
        - Sentiment: positive/neutral/negative
        - Emotion detection
        - Key phrases extraction
        """
        if not self.client:
            return self._mock_sentiment_analysis(comment, rating)

        prompt = f"""
        Analyze this feedback and provide sentiment analysis:
        
        Comment: {comment}
        Rating: {rating}/5
        
        Respond with JSON:
        {{
            "sentiment": "positive|neutral|negative",
            "confidence": 0.95,
            "emotion": "Detected emotion (e.g., enthusiasm, concern, frustration)",
            "key_phrases": ["phrase1", "phrase2"],
            "summary": "Brief summary of feedback tone"
        }}
        
        Only return valid JSON, no other text.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=300,
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            return self._mock_sentiment_analysis(comment, rating)

    def generate_project_insights(self, project_name: str, ideas_data: List[Dict]) -> Dict:
        """
        Generate insights about a project based on its ideas
        - Trending topics
        - Quality metrics
        - Recommendations
        """
        if not self.client:
            return self._mock_project_insights(project_name)

        ideas_summary = json.dumps(ideas_data[:5])  # Limit to first 5 for token efficiency
        
        prompt = f"""
        Analyze this project and its ideas to generate insights:
        
        Project: {project_name}
        Ideas: {ideas_summary}
        
        Respond with JSON:
        {{
            "trending_topics": ["topic1", "topic2", "topic3"],
            "strength": "What's working well",
            "opportunity": "Areas for improvement",
            "recommendation": "Specific action to boost the project",
            "focus_areas": ["area1", "area2"]
        }}
        
        Only return valid JSON, no other text.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=400,
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            return self._mock_project_insights(project_name)

    # Mock responses for when OpenAI is not available
    @staticmethod
    def _mock_idea_suggestions(title: str, description: str) -> Dict:
        """Mock response for development/demo without API"""
        return {
            "suggested_titles": [
                f"Enhanced: {title}",
                f"Improved {title}",
                f"Revolutionary {title}",
            ],
            "enhanced_description": f"{description} (This idea has great potential!)",
            "tags": ["innovation", "feature", "improvement"],
            "quality_score": 75.0,
            "feedback": "Well-articulated idea. Consider adding use cases."
        }

    @staticmethod
    def _mock_sentiment_analysis(comment: str, rating: int) -> Dict:
        sentiment_map = {
            5: "positive",
            4: "positive",
            3: "neutral",
            2: "negative",
            1: "negative",
        }
        return {
            "sentiment": sentiment_map.get(rating, "neutral"),
            "confidence": 0.85,
            "emotion": "enthusiastic" if rating >= 4 else "concerned" if rating <= 2 else "thoughtful",
            "key_phrases": ["constructive", "feedback"],
            "summary": f"Rating {rating}/5 feedback"
        }

    @staticmethod
    def _mock_project_insights(project_name: str) -> Dict:
        return {
            "trending_topics": ["innovation", "user-experience", "scalability"],
            "strength": "Strong community engagement",
            "opportunity": "Expand to mobile platforms",
            "recommendation": "Prioritize top-voted ideas for next sprint",
            "focus_areas": ["performance", "accessibility"]
        }


def get_ai_service() -> AIService:
    """Factory function to get AIService instance"""
    return AIService()
