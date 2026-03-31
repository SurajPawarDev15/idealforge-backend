# IdeaForge AI Integration

## Overview

IdeaForge now includes **AI-powered features** that enhance the platform's capabilities and make it more interactive:

- 🤖 **Idea Suggestions** - AI generates improved titles, descriptions, and tags
- 💭 **Sentiment Analysis** - AI analyzes the tone and emotion of feedback
- 📊 **Project Insights** - AI provides recommendations based on project ideas
- 🔍 **Smart Search** - Find similar ideas semantically
- 📈 **Usage Tracking** - Monitor AI feature usage

---

## Setup

### 1. Install Dependencies

```bash
pip install openai python-decouple celery redis
```

Or use the updated requirements:

```bash
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key (Optional)

The AI features work **with and without OpenAI API key**:

- **With API Key**: Uses real OpenAI GPT-3.5-Turbo models for powerful AI insights
- **Without API Key**: Uses smart mock responses for development/demo

To enable real OpenAI features, add to `.env`:

```env
OPENAI_API_KEY=sk-your-actual-key-here
OPENAI_MODEL=gpt-3.5-turbo
```

### 3. Run Migrations

```bash
python manage.py migrate
```

---

## API Endpoints

### 1. Suggest Idea Improvements

**POST** `/api/ai/suggest-idea/`

Generate AI suggestions for improving an idea.

**Request:**

```json
{
  "title": "Mobile App Feature",
  "description": "Add offline functionality to improve user experience when internet is unavailable"
}
```

**Response:**

```json
{
  "suggested_titles": [
    "Enhanced: Mobile App Feature",
    "Improved Mobile Offline Experience",
    "Revolutionary Offline-First Mobile App"
  ],
  "enhanced_description": "...",
  "tags": ["mobile", "innovation", "feature"],
  "quality_score": 85.5,
  "feedback": "Well-articulated idea..."
}
```

---

### 2. Analyze Feedback Sentiment

**POST** `/api/ai/analyze-feedback/`

AI analyzes the sentiment and emotion in feedback comments.

**Request:**

```json
{
  "comment": "This is a wonderful idea that will really help users!",
  "rating": 5
}
```

**Response:**

```json
{
  "sentiment": "positive",
  "confidence": 0.95,
  "emotion": "enthusiasm",
  "key_phrases": ["wonderful idea", "help users"],
  "summary": "Very positive feedback with strong enthusiasm"
}
```

**Sentiment Values:**

- `positive` 😊 - Encouraging, enthusiastic
- `neutral` 😐 - Balanced, informative
- `negative` 😞 - Concerned, critical

---

### 3. Get Project Insights

**POST** `/api/ai/project-insight/`

Generate AI-powered insights about a project based on its ideas.

**Request:**

```json
{
  "project_id": 1
}
```

**Response:**

```json
{
  "id": 1,
  "project": 1,
  "total_ideas": 12,
  "avg_idea_quality": 82.3,
  "sentiment_distribution": {
    "positive": 0.65,
    "neutral": 0.25,
    "negative": 0.1
  },
  "trending_topics": ["mobile", "performance", "user-experience"],
  "recommendations": "Prioritize mobile experience improvements based on community feedback",
  "generated_at": "2026-03-30T10:30:00Z",
  "updated_at": "2026-03-30T10:30:00Z"
}
```

---

### 4. Retrieve Idea Suggestion

**GET** `/api/ai/idea-suggestion/?idea_id=1`

Get stored AI suggestions for a specific idea.

---

### 5. Retrieve Feedback Sentiment

**GET** `/api/ai/feedback-sentiment/?feedback_id=1`

Get stored sentiment analysis for feedback.

---

### 6. Get Usage Statistics

**GET** `/api/ai/usage-stats/`

Track how many times each AI feature has been used.

**Response:**

```json
{
  "total_requests": 42,
  "by_feature": [
    {
      "feature": "suggestion",
      "count": 15
    },
    {
      "feature": "sentiment",
      "count": 20
    },
    {
      "feature": "insight",
      "count": 7
    }
  ]
}
```

---

## Data Models

### IdeaSuggestion

Stores AI-generated suggestions for ideas:

- `suggested_title` - AI-improved title
- `suggested_description` - Enhanced description
- `suggested_tags` - Auto-generated topic tags
- `quality_score` - Idea quality score (0-100)
- `is_duplicate_risk` - Whether idea is similar to others
- `similar_ideas` - IDs of related ideas

### FeedbackSentiment

Stores sentiment analysis results:

- `sentiment` - positive/neutral/negative
- `confidence_score` - How confident the analysis is (0-1)
- `emotion` - Detected emotion (enthusiasm, concern, etc.)
- `key_phrases` - Important phrases extracted from comment

### ProjectInsight

Stores insights about projects:

- `total_ideas` - Number of ideas in project
- `avg_idea_quality` - Average quality across ideas
- `sentiment_distribution` - Breakdown of positive/neutral/negative
- `trending_topics` - Most common themes
- `recommendations` - Actionable next steps

### AIUsage

Tracks API usage for monitoring:

- `feature` - Which AI feature was used
- `tokens_used` - OpenAI tokens consumed
- `cost_usd` - Estimated cost
- `status` - Success/failure

---

## Curl Examples

### Generate Idea Suggestions

```bash
curl -X POST http://localhost:8000/api/ai/suggest-idea/ \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "title":"New Feature Idea",
    "description":"This would help users manage their tasks better"
  }'
```

### Analyze Feedback Sentiment

```bash
curl -X POST http://localhost:8000/api/ai/analyze-feedback/ \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "comment":"Excellent idea! I would definitely use this feature",
    "rating": 5
  }'
```

### Get Project Insights

```bash
curl -X POST http://localhost:8000/api/ai/project-insight/ \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"project_id": 1}'
```

### Check Usage Statistics

```bash
curl -X GET http://localhost:8000/api/ai/usage-stats/ \
  -H "Authorization: Bearer <TOKEN>"
```

---

## Development vs Production

### Without OpenAI API Key (Development)

- ✅ Works with mock responses
- ✅ Perfect for testing, demos, UI development
- ❌ Responses are templated (not real AI)
- ❌ No real sentiment analysis

### With OpenAI API Key (Production)

- ✅ Real GPT-3.5-Turbo powered suggestions
- ✅ Actual sentiment analysis using OpenAI
- ✅ Genuine project insights
- ❌ Requires API key (costs per token)
- ❌ Depends on OpenAI availability

---

## Admin Dashboard

Access the Django admin interface to manage AI data:

```
http://localhost:8000/admin/ai/
```

View and filter:

- **Idea Suggestions** - See AI suggestions and quality scores
- **Feedback Sentiment** - Review sentiment analysis results
- **Project Insights** - View project recommendations
- **AI Usage** - Monitor feature usage and costs

---

## Architecture

```
apps/ai/
├── models.py          # IdeaSuggestion, FeedbackSentiment, ProjectInsight, AIUsage
├── serializers.py     # Input/output serializers
├── services.py        # AIService with OpenAI integration
├── views.py           # API ViewSet with endpoints
├── urls.py            # URL routing
├── admin.py           # Django admin registration
├── tests.py           # Unit tests
└── migrations/        # Database migrations
```

**Key Components:**

- **AIService** (`services.py`) - Handles all AI logic, with OpenAI fallback to mocks
- **ViewSet** (`views.py`) - REST API endpoints, handles authentication + logging
- **Models** - Store AI analysis results for historical tracking
- **Serializers** - Validate inputs, format responses

---

## Future Enhancements

- [ ] **Async Celery Tasks** - Long-running AI operations don't block requests
- [ ] **Caching** - Cache similar idea searches with Redis
- [ ] **Fine-tuned Models** - Train custom models on project data
- [ ] **Multi-language Support** - Analyze feedback in different languages
- [ ] **Idea Voting** - Users upvote ideas, AI ranks by popularity
- [ ] **Custom Scenarios** - Define project-specific AI behaviors

---

## Troubleshooting

### All requests return mock responses

- You haven't set `OPENAI_API_KEY` in `.env`
- Check: `AI_ENABLED` in Django admin or logs

### OpenAI API errors

- Verify API key is correct: `echo $OPENAI_API_KEY`
- Check OpenAI account has credits
- Verify internet connection

### Tests fail

```bash
# Run AI tests
python manage.py test apps.ai.tests -v 2
```

---

## References

- [OpenAI API Docs](https://platform.openai.com/docs)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [drf-spectacular Docs](https://drf-spectacular.readthedocs.io/)
