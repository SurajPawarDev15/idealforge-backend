# IdeaForge API Client Examples

Quick curl examples for testing the IdeaForge API locally.

## Setup

Before testing, start the server:

```bash
python manage.py runserver
```

---

## 1. User Registration

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "password": "StrongPassword123!"
  }'
```

---

## 2. Login & Get JWT Token

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "password": "StrongPassword123!"
  }' | jq '.access'
```

Save the `access` token for use in subsequent requests.

---

## 3. Create Unique Project

```bash
curl -X POST http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "UniqueProject1",
    "description": "This is my first unique project",
    "is_active": true
  }'
```

**Note**: Project names are globally unique. Attempting to create a project with the same name will return a 400 error.

---

## 4. List User Projects

```bash
curl -X GET http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

Only returns projects owned by the authenticated user.

---

## 5. Update Project

```bash
curl -X PUT http://localhost:8000/api/projects/1/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "UpdatedProjectName",
    "description": "Updated description",
    "is_active": false
  }'
```

---

## 6. Delete Project

```bash
curl -X DELETE http://localhost:8000/api/projects/1/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

---

## 7. Create Idea

```bash
curl -X POST http://localhost:8000/api/ideas/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Amazing Idea",
    "description": "This is a great idea for a new feature",
    "category": "Feature Request"
  }'
```

---

## 8. List Ideas

```bash
curl -X GET http://localhost:8000/api/ideas/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

---

## 9. Create Feedback

```bash
curl -X POST http://localhost:8000/api/feedback/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "idea": 1,
    "comment": "This is great feedback on the idea",
    "rating": 5
  }'
```

---

## 10. Refresh Access Token

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "<REFRESH_TOKEN>"
  }'
```

---

## Tips

- Replace `<ACCESS_TOKEN>` with your actual JWT token
- Use `| jq` to format JSON output (requires `jq` installation)
- Use `| python -m json.tool` instead if `jq` is not available
- Add `-v` flag to curl for verbose output (shows headers, etc.)
- Swagger UI available at: http://localhost:8000/api/schema/swagger-ui/

---

## Error Handling

Common error responses:

| Code | Reason                                         |
| ---- | ---------------------------------------------- |
| 400  | Bad request (validation error)                 |
| 401  | Unauthorized (missing/invalid token)           |
| 403  | Forbidden (permission denied)                  |
| 404  | Not found                                      |
| 409  | Conflict (e.g., duplicate unique project name) |
| 500  | Server error                                   |
