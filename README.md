# IdeaForge API Backend

A Django REST Framework API for managing ideas, feedback, and unique projects with JWT authentication and comprehensive OpenAPI/Swagger documentation.

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- pip / Virtual Environment

### Installation

```bash
# Clone and navigate
git clone <repo-url>
cd backend

# Create virtual environment
python -m venv env
source env/Scripts/activate  # On Windows
# or
source env/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional, for admin panel)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

Server runs at: `http://localhost:8000`

---

## ⚙️ Environment Configuration

### Single `.env` File Setup

All configuration uses a single `.env` file in the project root:

```bash
# Copy default .env file (already provided)
# Edit with your local settings
nano .env  # or edit in your editor
```

**Key variables in `.env`:**

- `DEBUG=True` - Development mode (set to False in production)
- `SECRET_KEY` - Django secret key
- `ALLOWED_HOSTS` - Comma-separated allowed domains
- `DB_ENGINE` - Database backend (sqlite3 or postgresql)
- `OPENAI_API_KEY` - Optional, for AI features

**.env is automatically ignored from git** (see `.gitignore`), so your secrets stay safe.

### Database Configuration

**Local development (SQLite, default):**

```env
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
```

**Production (PostgreSQL):**

```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=ideaforge_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

---

## 📚 API Documentation

### Interactive Docs

- **Swagger UI**: http://localhost:8000/swagger/ or http://localhost:8000/api/schema/swagger-ui/
- **ReDoc**: http://localhost:8000/redoc/ or http://localhost:8000/api/schema/redoc/
- **OpenAPI JSON**: http://localhost:8000/openapi.json or http://localhost:8000/api/schema/

### Generate OpenAPI Schema Snapshot

```bash
python manage.py export_openapi --output docs/openapi.json
```

---

## 🔐 Authentication

All endpoints (except registration) require JWT Bearer token.

### 1. Register User

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"StrongPass123"}'
```

### 2. Get JWT Token

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"StrongPass123"}'
```

Response:

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Use Token in Requests

```bash
curl -X GET http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

---

## 📋 API Endpoints

### Authentication

- `POST /api/auth/register/` - Register new user
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh access token

### Ideas

- `GET /api/ideas/` - List all ideas
- `POST /api/ideas/` - Create idea
- `GET /api/ideas/{id}/` - Retrieve idea
- `PUT /api/ideas/{id}/` - Update idea
- `DELETE /api/ideas/{id}/` - Delete idea

**Fields**: `id`, `user`, `title`, `description`, `category`, `created_at`

### Feedback

- `GET /api/feedback/` - List all feedback
- `POST /api/feedback/` - Create feedback
- `GET /api/feedback/{id}/` - Retrieve feedback
- `PUT /api/feedback/{id}/` - Update feedback
- `DELETE /api/feedback/{id}/` - Delete feedback

**Fields**: `id`, `idea` (FK), `user` (FK), `comment`, `rating`, `created_at`

### Projects (Unique)

- `GET /api/projects/` - List user's projects
- `POST /api/projects/` - Create unique project (restricted to user)
- `GET /api/projects/{id}/` - Retrieve project
- `PUT /api/projects/{id}/` - Update project
- `DELETE /api/projects/{id}/` - Delete project

**Fields**: `id`, `owner` (FK), `name` (unique), `description`, `is_active`, `created_at`

**Key constraint**: Project `name` must be globally unique.

---

## 🧪 Testing

### Run All Tests

```bash
python manage.py test
```

### Run Specific App Tests

```bash
python manage.py test apps.projects.tests -v 2
```

### Test Coverage

- Project unique name constraint
- User project ownership isolation
- Authentication & permissions

---

## 📂 Project Structure

```
backend/
├── manage.py
├── requirements.txt
├── docs/
│   └── openapi.json           # Exported OpenAPI schema
├── config/
│   ├── settings.py            # Django settings + REST_FRAMEWORK config
│   ├── urls.py                # URL routing (includes Swagger endpoints)
│   └── wsgi.py / asgi.py
├── apps/
│   ├── users/
│   │   ├── models.py          # Custom User model
│   │   ├── serializers.py     # RegisterSerializer
│   │   ├── views.py           # RegisterView
│   │   ├── urls.py
│   │   └── admin.py
│   ├── ideas/
│   │   ├── models.py          # Idea model
│   │   ├── serializers.py
│   │   ├── views.py           # IdeaViewSet
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   ├── feedback/
│   │   ├── models.py          # Feedback model (FK to Idea + User)
│   │   ├── serializers.py
│   │   ├── views.py           # FeedbackViewSet
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   └── projects/
│       ├── models.py          # Project model (unique name constraint)
│       ├── serializers.py
│       ├── views.py           # ProjectViewSet (user-scoped)
│       ├── urls.py
│       ├── admin.py
│       ├── tests.py           # 3 tests for unique behavior + isolation
│       └── management/
│           └── commands/
│               └── export_openapi.py  # CLI: export schema to JSON
└── env/                        # Virtual environment

```

---

## ⚙️ Configuration

### Database

- Default: SQLite (`db.sqlite3`)
- For production: Use PostgreSQL in `settings.py` `DATABASES`

### JWT Token Lifetime

- Access token: 5 days (configurable in `SIMPLE_JWT` settings)
- Refresh token: 24 hours (default)

### CORS Settings

- Currently: `CORS_ALLOW_ALL_ORIGINS = True` (development only)
- For production: Set `CORS_ALLOWED_ORIGINS` to specific domains

---

## 🛠️ Development Commands

```bash
# Run development server
python manage.py runserver

# Create new app
python manage.py startapp <app_name> apps/<app_name>

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# System checks
python manage.py check

# Export OpenAPI schema
python manage.py export_openapi --output docs/openapi.json

# Run tests
python manage.py test
```

---

## 🚀 Deployment Checklist

- [ ] Update `.env` with production values (or set system environment variables)
- [ ] Set `DEBUG = False` in `.env`
- [ ] Update `ALLOWED_HOSTS` in `.env` with production domain
- [ ] Switch to PostgreSQL database in `.env`
- [ ] Set `CORS_ALLOWED_ORIGINS` in `.env` to specific origins
- [ ] Generate new `SECRET_KEY` and update in `.env`
- [ ] Never commit `.env` to git (already in `.gitignore`)
- [ ] Run `python manage.py collectstatic` for static files
- [ ] Set up HTTPS / SSL certificate
- [ ] Use production WSGI server (Gunicorn, uWSGI)

---

## 📝 License

MIT License - See LICENSE file for details

---

## 🤝 Support

For issues or questions:

- Check API docs at `/api/schema/swagger-ui/`
- Review test cases in `apps/*/tests.py`
- Open GitHub issue
