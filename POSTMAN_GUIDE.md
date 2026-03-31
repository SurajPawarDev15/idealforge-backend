# IdeaForge API - Complete Postman CRUD Guide

## 📋 Table of Contents

1. [Authentication](#authentication)
2. [Users](#users)
3. [Ideas](#ideas)
4. [Feedback](#feedback)
5. [Projects](#projects)
6. [AI Features](#ai-features)

---

## 🔐 Authentication

### Step 1: Register New User

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/auth/register/`

**Headers:**

```
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "username": "alice",
  "password": "StrongPass123!"
}
```

**Expected Response (201):**

```json
{
  "id": 1,
  "username": "alice",
  "email": ""
}
```

---

### Step 2: Login & Get JWT Token

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/token/`

**Headers:**

```
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "username": "alice",
  "password": "StrongPass123!"
}
```

**Expected Response (200):**

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**⚠️ IMPORTANT:** Copy the `access` token value. You'll use it in all subsequent requests.

---

### Step 3: Refresh Token (When Access Expires)

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/token/refresh/`

**Headers:**

```
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Expected Response (200):**

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

## 👥 Users

### Get Current User Profile

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/auth/profile/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@example.com",
  "date_joined": "2026-03-30T10:00:00Z"
}
```

---

## 💡 Ideas

### 1. Create Idea

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/ideas/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "title": "Mobile App Feature",
  "description": "Add offline functionality to improve user experience when internet is unavailable",
  "category": "Feature Request"
}
```

**Expected Response (201):**

```json
{
  "id": 1,
  "user": 1,
  "title": "Mobile App Feature",
  "description": "Add offline functionality...",
  "category": "Feature Request",
  "created_at": "2026-03-30T10:15:00Z"
}
```

---

### 2. List All Ideas

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/ideas/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
[
  {
    "id": 1,
    "user": 1,
    "title": "Mobile App Feature",
    "description": "Add offline functionality...",
    "category": "Feature Request",
    "created_at": "2026-03-30T10:15:00Z"
  },
  {
    "id": 2,
    "user": 1,
    "title": "Dark Mode Support",
    "description": "Add dark theme for better night viewing",
    "category": "UI/UX",
    "created_at": "2026-03-30T10:20:00Z"
  }
]
```

---

### 3. Get Specific Idea

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/ideas/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
{
  "id": 1,
  "user": 1,
  "title": "Mobile App Feature",
  "description": "Add offline functionality...",
  "category": "Feature Request",
  "created_at": "2026-03-30T10:15:00Z"
}
```

---

### 4. Update Idea

**Method:** `PUT`  
**URL:** `http://127.0.0.1:8000/api/ideas/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "title": "Enhanced Mobile App Feature",
  "description": "Add advanced offline functionality with sync when online",
  "category": "Feature Request"
}
```

**Expected Response (200):**

```json
{
  "id": 1,
  "user": 1,
  "title": "Enhanced Mobile App Feature",
  "description": "Add advanced offline functionality...",
  "category": "Feature Request",
  "created_at": "2026-03-30T10:15:00Z"
}
```

---

### 5. Delete Idea

**Method:** `DELETE`  
**URL:** `http://127.0.0.1:8000/api/ideas/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (204):** No content

---

## 💬 Feedback

### 1. Create Feedback

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/feedback/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "idea": 1,
  "comment": "This is a great idea! I would definitely use this feature. It would save me so much time.",
  "rating": 5
}
```

**Expected Response (201):**

```json
{
  "id": 1,
  "idea": 1,
  "user": 1,
  "comment": "This is a great idea!...",
  "rating": 5,
  "created_at": "2026-03-30T10:25:00Z"
}
```

---

### 2. List All Feedback

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/feedback/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
[
  {
    "id": 1,
    "idea": 1,
    "user": 1,
    "comment": "This is a great idea!...",
    "rating": 5,
    "created_at": "2026-03-30T10:25:00Z"
  },
  {
    "id": 2,
    "idea": 1,
    "user": 2,
    "comment": "Needs more refinement",
    "rating": 3,
    "created_at": "2026-03-30T10:30:00Z"
  }
]
```

---

### 3. Get Specific Feedback

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/feedback/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
{
  "id": 1,
  "idea": 1,
  "user": 1,
  "comment": "This is a great idea!...",
  "rating": 5,
  "created_at": "2026-03-30T10:25:00Z"
}
```

---

### 4. Update Feedback

**Method:** `PUT`  
**URL:** `http://127.0.0.1:8000/api/feedback/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "idea": 1,
  "comment": "Updated: This idea is excellent and practical!",
  "rating": 5
}
```

**Expected Response (200):**

```json
{
  "id": 1,
  "idea": 1,
  "user": 1,
  "comment": "Updated: This idea is excellent...",
  "rating": 5,
  "created_at": "2026-03-30T10:25:00Z"
}
```

---

### 5. Delete Feedback

**Method:** `DELETE`  
**URL:** `http://127.0.0.1:8000/api/feedback/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (204):** No content

---

## 🎯 Projects

### 1. Create Unique Project

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/projects/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "name": "NextGenApp",
  "description": "Building the next generation of mobile applications",
  "is_active": true
}
```

**Expected Response (201):**

```json
{
  "id": 1,
  "owner": 1,
  "name": "NextGenApp",
  "description": "Building the next generation...",
  "is_active": true,
  "created_at": "2026-03-30T10:35:00Z"
}
```

**⚠️ NOTE:** Project names must be globally unique. Trying to create another project with same name will return 400 error.

---

### 2. List User's Projects

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/projects/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
[
  {
    "id": 1,
    "owner": 1,
    "name": "NextGenApp",
    "description": "Building the next generation...",
    "is_active": true,
    "created_at": "2026-03-30T10:35:00Z"
  },
  {
    "id": 2,
    "owner": 1,
    "name": "CloudServices",
    "description": "Cloud-based service platform",
    "is_active": true,
    "created_at": "2026-03-30T10:40:00Z"
  }
]
```

**Note:** Only shows projects owned by the authenticated user

---

### 3. Get Specific Project

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/projects/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

```json
{
  "id": 1,
  "owner": 1,
  "name": "NextGenApp",
  "description": "Building the next generation...",
  "is_active": true,
  "created_at": "2026-03-30T10:35:00Z"
}
```

---

### 4. Update Project

**Method:** `PUT`  
**URL:** `http://127.0.0.1:8000/api/projects/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "name": "NextGenApp",
  "description": "Building the next generation of mobile applications with AI integration",
  "is_active": true
}
```

**Expected Response (200):**

```json
{
  "id": 1,
  "owner": 1,
  "name": "NextGenApp",
  "description": "Building the next generation of mobile applications with AI integration",
  "is_active": true,
  "created_at": "2026-03-30T10:35:00Z"
}
```

---

### 5. Delete Project

**Method:** `DELETE`  
**URL:** `http://127.0.0.1:8000/api/projects/1/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (204):** No content

---

## 🤖 AI Features

### 1. Generate Idea Suggestions

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/ai/suggest-idea/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "title": "Real-time Notifications",
  "description": "Add push notifications to keep users updated about important events in real-time"
}
```

**Expected Response (200):**

```json
{
  "suggested_titles": [
    "Enhanced: Real-time Notifications",
    "Improved Real-time User Alerts",
    "Revolutionary Instant Notification System"
  ],
  "enhanced_description": "Add push notifications to keep users updated...",
  "tags": ["notifications", "real-time", "feature"],
  "quality_score": 85.5,
  "feedback": "Well-articulated idea with clear value proposition..."
}
```

---

### 2. Analyze Feedback Sentiment

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/ai/analyze-feedback/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "comment": "This is absolutely amazing! The idea will revolutionize how we work!",
  "rating": 5
}
```

**Expected Response (200):**

```json
{
  "sentiment": "positive",
  "confidence": 0.95,
  "emotion": "enthusiasm",
  "key_phrases": ["absolutely amazing", "revolutionize"],
  "summary": "Very positive feedback with strong enthusiasm"
}
```

---

### 3. Get Project Insights

**Method:** `POST`  
**URL:** `http://127.0.0.1:8000/api/ai/project-insight/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Body (JSON):**

```json
{
  "project_id": 1
}
```

**Expected Response (200):**

```json
{
  "id": 1,
  "project": 1,
  "total_ideas": 5,
  "avg_idea_quality": 82.3,
  "sentiment_distribution": {
    "positive": 0.65,
    "neutral": 0.25,
    "negative": 0.1
  },
  "trending_topics": ["mobile", "performance", "user-experience"],
  "recommendations": "Prioritize mobile experience improvements",
  "generated_at": "2026-03-30T10:50:00Z",
  "updated_at": "2026-03-30T10:50:00Z"
}
```

---

### 4. Get AI Usage Statistics

**Method:** `GET`  
**URL:** `http://127.0.0.1:8000/api/ai/usage-stats/`

**Headers:**

```
Authorization: Bearer <YOUR_ACCESS_TOKEN>
Content-Type: application/json
```

**Expected Response (200):**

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

## 🔍 API Documentation

Access the interactive API docs:

- **Swagger UI:** `http://127.0.0.1:8000/swagger/`
- **ReDoc:** `http://127.0.0.1:8000/redoc/`
- **OpenAPI JSON:** `http://127.0.0.1:8000/openapi.json`

---

## ⚠️ Common Errors & Solutions

### 401 Unauthorized

```json
{ "detail": "Invalid token or no token provided" }
```

**Solution:** Add correct `Authorization: Bearer <TOKEN>` header

### 403 Forbidden

```json
{ "detail": "You do not have permission to perform this action" }
```

**Solution:** Can only modify own resources (ideas, projects, feedback)

### 400 Bad Request

```json
{ "field": ["This field is required"] }
```

**Solution:** Check required fields in your JSON body

### 404 Not Found

```json
{ "detail": "Not found" }
```

**Solution:** Check if the resource ID exists and belongs to you

### 409 Conflict (Projects only)

```json
{ "name": ["This field must be unique"] }
```

**Solution:** Use a different project name (names are globally unique)

---

## 💾 Postman Import Tips

1. Create a new Collection: `IdeaForge API`
2. Create folders: `Auth`, `Ideas`, `Feedback`, `Projects`, `AI`
3. Add requests from this guide
4. Create an environment variable: `BASE_URL = http://127.0.0.1:8000`
5. Create a variable: `TOKEN = <your_access_token>`
6. Use `{{BASE_URL}}/api/ideas/` and `Authorization: Bearer {{TOKEN}}`

---

## 🚀 Workflow Example

1. **Register:** POST to `/api/auth/register/`
2. **Login:** POST to `/api/token/` → get `access` token
3. **Create Project:** POST to `/api/projects/`
4. **Create Idea:** POST to `/api/ideas/`
5. **Create Feedback:** POST to `/api/feedback/`
6. **Get AI Suggestion:** POST to `/api/ai/suggest-idea/`
7. **Get Sentiment:** POST to `/api/ai/analyze-feedback/`
8. **Get Insights:** POST to `/api/ai/project-insight/`
