# 🔌 Complete API Endpoints Reference

**Quick reference for all API endpoints in the system**

---

## 📑 Table of Contents

- [Auth Endpoints](#auth-endpoints) 
- [Feedback Endpoints](#feedback-endpoints)
- [Statistics Endpoints](#statistics-endpoints)
- [Health Check Endpoints](#health-check-endpoints)
- [AI/NLP Endpoints](#ainlp-endpoints)
- [Response Format](#response-format)
- [Error Codes](#error-codes)

---

## 🔐 Auth Endpoints

### Base URL
```
http://localhost:5000/api/auth
```

### POST /login

**Purpose:** User login with email and password

**Request:**
```http
POST http://localhost:5000/api/auth/login
Content-Type: application/json

{
  "email": "student1@school.local",
  "password": "password123"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Đăng nhập thành công",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "email": "student1@school.local",
      "full_name": "Nguyễn Văn A",
      "role": "student",
      "student_id": "SV001",
      "class": "10A",
      "is_active": true,
      "created_at": "2026-04-13T10:00:00Z"
    }
  }
}
```

**Error (401):**
```json
{
  "success": false,
  "message": "Email hoặc mật khẩu không chính xác",
  "errors": null
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "student1@school.local",
    "password": "password123"
  }'
```

---

### GET /me

**Purpose:** Get current authenticated user info

**Request:**
```http
GET http://localhost:5000/api/auth/me
Authorization: Bearer <JWT_TOKEN>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Thành công",
  "data": {
    "id": 1,
    "email": "student1@school.local",
    "full_name": "Nguyễn Văn A",
    "role": "student",
    "student_id": "SV001",
    "class": "10A",
    "is_active": true,
    "created_at": "2026-04-13T10:00:00Z"
  }
}
```

**cURL Example:**
```bash
curl http://localhost:5000/api/auth/me \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

### POST /logout

**Purpose:** Logout current user (client-side token removal)

**Request:**
```http
POST http://localhost:5000/api/auth/logout
Authorization: Bearer <JWT_TOKEN>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Đăng xuất thành công",
  "data": null
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:5000/api/auth/logout \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

---

## 📋 Feedback Endpoints

### Base URL
```
http://localhost:5000/api/feedbacks
```

### POST / (Create Feedback)

**Purpose:** Submit new feedback (Students only)

**Request:**
```http
POST http://localhost:5000/api/feedbacks
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json

{
  "title": "Bàn ghế lớp 10A cũ, cần thay mới",
  "content": "Các bàn ghế lớp 10A quá cũ, nhiều chiếc bị hỏng, khó chịu. Xin nhà trường sửa chữa hoặc thay mới.",
  "initial_category": "Cơ sở vật chất"
}
```

**Response (201):**
```json
{
  "success": true,
  "message": "Gửi phản ánh thành công",
  "data": {
    "id": 1,
    "student_id": 1,
    "student_name": "Nguyễn Văn A",
    "title": "Bàn ghế lớp 10A cũ, cần thay mới",
    "content": "Các bàn ghế lớp 10A quá cũ...",
    "initial_category": "Cơ sở vật chất",
    "predicted_category": "Cơ sở vật chất",
    "predicted_priority": "low",
    "confidence_score": 0.87,
    "status": "pending",
    "created_at": "2026-04-13T12:30:00Z"
  }
}
```

**Validation Rules:**
- `title`: minimum 3 characters
- `content`: minimum 10 characters
- `initial_category`: optional, string

**cURL Example:**
```bash
curl -X POST http://localhost:5000/api/feedbacks \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Bàn ghế lớp 10A cũ",
    "content": "Các bàn ghế lớp 10A quá cũ, cần thay mới",
    "initial_category": "Cơ sở vật chất"
  }'
```

---

### GET / (List Feedbacks)

**Purpose:** Get feedbacks list (paginated, role-based filtering)

**Request:**
```http
GET http://localhost:5000/api/feedbacks?page=1&limit=10&status=pending&priority=high
Authorization: Bearer <JWT_TOKEN>
```

**Query Parameters:**
| Parameter | Type | Default | Options | Description |
|-----------|------|---------|---------|-------------|
| page | int | 1 | 1, 2, 3... | Page number |
| limit | int | 10 | 1-100 | Items per page |
| status | string | null | pending, in_progress, resolved, closed | Filter by status |
| priority | string | null | low, medium, high, critical | Filter by priority |

**Response (200):**
```json
{
  "success": true,
  "message": "Thành công",
  "data": [
    {
      "id": 1,
      "student_id": 1,
      "student_name": "Nguyễn Văn A",
      "title": "Bàn ghế lớp 10A cũ",
      "content": "Các bàn ghế lớp 10A quá cũ...",
      "predicted_category": "Cơ sở vật chất",
      "predicted_priority": "low",
      "confidence_score": 0.87,
      "status": "pending",
      "created_at": "2026-04-13T12:30:00Z"
    }
  ],
  "pagination": {
    "total": 42,
    "page": 1,
    "limit": 10,
    "pages": 5
  }
}
```

**cURL Example:**
```bash
curl "http://localhost:5000/api/feedbacks?page=1&limit=10" \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

---

### GET /:id (Get Single Feedback)

**Purpose:** Get details of specific feedback

**Request:**
```http
GET http://localhost:5000/api/feedbacks/1
Authorization: Bearer <JWT_TOKEN>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Thành công",
  "data": {
    "id": 1,
    "student_id": 1,
    "student_name": "Nguyễn Văn A",
    "student_email": "student1@school.local",
    "title": "Bàn ghế lớp 10A cũ",
    "content": "Chi tiết đầy đủ...",
    "predicted_category": "Cơ sở vật chất",
    "predicted_priority": "low",
    "confidence_score": 0.87,
    "status": "pending",
    "resolution_notes": null,
    "resolved_by": null,
    "resolved_at": null,
    "created_at": "2026-04-13T12:30:00Z",
    "updated_at": "2026-04-13T12:30:00Z"
  }
}
```

**cURL Example:**
```bash
curl http://localhost:5000/api/feedbacks/1 \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

---

### PATCH /:id (Update Feedback)

**Purpose:** Update feedback status and notes (Managers only)

**Request:**
```http
PATCH http://localhost:5000/api/feedbacks/1
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json

{
  "status": "resolved",
  "resolution_notes": "Đã xác nhận vấn đề. Sẽ thay mới bàn ghế trong tháng tới."
}
```

**Valid Status Values:**
- `pending` - Newly submitted
- `in_progress` - Being worked on
- `resolved` - Resolved with notes
- `closed` - Completed

**Response (200):**
```json
{
  "success": true,
  "message": "Cập nhật thành công",
  "data": {
    "id": 1,
    "status": "resolved",
    "resolution_notes": "Đã xác nhận vấn đề...",
    "resolved_by": 7,
    "resolved_at": "2026-04-13T14:00:00Z"
  }
}
```

**cURL Example:**
```bash
curl -X PATCH http://localhost:5000/api/feedbacks/1 \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "resolved",
    "resolution_notes": "Đã xác nhận vấn đề"
  }'
```

---

## 🔍 Search & Stats Endpoints

### GET /search/query

**Purpose:** Search feedbacks by keyword (title + content)

**Request:**
```http
GET http://localhost:5000/api/feedbacks/search/query?q=bàn+ghế&page=1&limit=10
Authorization: Bearer <JWT_TOKEN>
```

**Query Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| q | string | Yes | Search keyword |
| page | int | No | Page number (default: 1) |
| limit | int | No | Items per page (default: 10) |

**Response (200):**
```json
{
  "success": true,
  "message": "Thành công",
  "data": [
    {
      "id": 1,
      "student_name": "Nguyễn Văn A",
      "title": "Bàn ghế lớp 10A cũ...",
      "content": "...",
      "predicted_category": "Cơ sở vật chất",
      "predicted_priority": "low",
      "status": "pending"
    }
  ],
  "pagination": {
    "total": 3,
    "page": 1,
    "limit": 10,
    "pages": 1
  }
}
```

**cURL Example:**
```bash
curl "http://localhost:5000/api/feedbacks/search/query?q=bàn" \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

---

### GET /stats/overview

**Purpose:** Get statistics dashboard data (Managers only)

**Request:**
```http
GET http://localhost:5000/api/feedbacks/stats/overview
Authorization: Bearer <JWT_TOKEN>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Thành công",
  "data": {
    "byStatus": {
      "pending": 15,
      "in_progress": 8,
      "resolved": 12,
      "closed": 5
    },
    "byPriority": {
      "low": 12,
      "medium": 18,
      "high": 8,
      "critical": 2
    },
    "byCategory": {
      "Cơ sở vật chất": 10,
      "Giáo dục": 8,
      "Nhân viên": 6,
      "An toàn": 5,
      "Hành chính": 3,
      "Bạo lực học đường": 2,
      "Khác": 4
    },
    "recent": [
      {
        "date": "2026-04-13",
        "count": 5
      },
      {
        "date": "2026-04-12",
        "count": 3
      }
    ]
  }
}
```

**cURL Example:**
```bash
curl http://localhost:5000/api/feedbacks/stats/overview \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

---

## 💚 Health Check Endpoints

### GET /health

**Purpose:** Check server health

**Request:**
```http
GET http://localhost:5000/health
```

**Response (200):**
```json
{
  "status": "ok",
  "timestamp": "2026-04-13T14:30:00.000Z"
}
```

---

### GET /health/db

**Purpose:** Check database connection

**Request:**
```http
GET http://localhost:5000/health/db
```

**Response (200):**
```json
{
  "status": "ok",
  "database": "mysql",
  "timestamp": "2026-04-13T14:30:00.000Z"
}
```

---

### GET /health/ai

**Purpose:** Check AI service availability

**Request:**
```http
GET http://localhost:5000/health/ai
```

**Response (200):**
```json
{
  "status": "ok",
  "service": "nlp",
  "timestamp": "2026-04-13T14:30:00.000Z"
}
```

---

## 🤖 AI/NLP Endpoints

### Base URL
```
http://localhost:5001/api
```

### POST /predict

**Purpose:** Predict feedback category and priority

**Request:**
```http
POST http://localhost:5001/api/predict
Content-Type: application/json

{
  "text": "Bàn ghế lớp 10A cũ, cần thay mới"
}
```

**Response (200):**
```json
{
  "category": "Cơ sở vật chất",
  "category_id": 0,
  "priority": "low",
  "priority_id": 0,
  "confidence": 0.87,
  "details": {
    "category_scores": {
      "Cơ sở vật chất": 0.87,
      "Giáo dục": 0.05,
      "Nhân viên": 0.03,
      "An toàn": 0.02,
      "Hành chính": 0.01,
      "Bạo lực học đường": 0.01,
      "Khác": 0.01
    },
    "priority_scores": {
      "low": 0.78,
      "medium": 0.15,
      "high": 0.05,
      "critical": 0.02
    }
  }
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:5001/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bàn ghế lớp 10A cũ"}'
```

---

### POST /predict-batch

**Purpose:** Predict for multiple texts

**Request:**
```http
POST http://localhost:5001/api/predict-batch
Content-Type: application/json

{
  "texts": [
    "Bàn ghế cũ",
    "Giáo viên dạy tốt",
    "Có bạo lực trong trường"
  ]
}
```

**Response (200):**
```json
{
  "predictions": [
    {
      "text": "Bàn ghế cũ",
      "category": "Cơ sở vật chất",
      "priority": "low",
      "confidence": 0.85
    },
    {
      "text": "Giáo viên dạy tốt",
      "category": "Giáo dục",
      "priority": "low",
      "confidence": 0.92
    },
    {
      "text": "Có bạo lực trong trường",
      "category": "Bạo lực học đường",
      "priority": "critical",
      "confidence": 0.95
    }
  ]
}
```

---

### GET /categories

**Purpose:** Get all available categories

**Request:**
```http
GET http://localhost:5001/api/categories
```

**Response (200):**
```json
{
  "categories": [
    {"id": 0, "name": "Cơ sở vật chất"},
    {"id": 1, "name": "Giáo dục"},
    {"id": 2, "name": "Nhân viên"},
    {"id": 3, "name": "An toàn"},
    {"id": 4, "name": "Hành chính"},
    {"id": 5, "name": "Bạo lực học đường"},
    {"id": 6, "name": "Khác"}
  ]
}
```

---

### GET /priorities

**Purpose:** Get all priority levels

**Request:**
```http
GET http://localhost:5001/api/priorities
```

**Response (200):**
```json
{
  "priorities": [
    {"id": 0, "name": "low"},
    {"id": 1, "name": "medium"},
    {"id": 2, "name": "high"},
    {"id": 3, "name": "critical"}
  ]
}
```

---

## 📤 Response Format

### Success Response

```json
{
  "success": true,
  "message": "Vietnamese or English message",
  "data": {
    /* Response data */
  }
}
```

### Error Response

```json
{
  "success": false,
  "message": "Error description",
  "errors": null
}
```

### Paginated Response

```json
{
  "success": true,
  "message": "Thành công",
  "data": [ /* items */ ],
  "pagination": {
    "total": 42,
    "page": 1,
    "limit": 10,
    "pages": 5
  }
}
```

---

## ❌ Error Codes

### HTTP 200 - OK
```
Endpoint executed successfully
```

### HTTP 201 - Created
```
Resource successfully created
```

### HTTP 400 - Bad Request
```json
{
  "success": false,
  "message": "Title phải ít nhất 3 ký tự",
  "errors": null
}
```

### HTTP 401 - Unauthorized
```json
{
  "success": false,
  "message": "Thiếu token xác thực",
  "errors": null
}
```

### HTTP 403 - Forbidden
```json
{
  "success": false,
  "message": "Chỉ quản lý được phép truy cập",
  "errors": null
}
```

### HTTP 404 - Not Found
```json
{
  "success": false,
  "message": "Không tìm thấy phản ánh",
  "errors": null
}
```

### HTTP 500 - Server Error
```json
{
  "success": false,
  "message": "Lỗi máy chủ nội bộ",
  "errors": null
}
```

---

## 🔑 Authentication

All endpoints (except `/login` and `/health/*`) require JWT token:

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Get Token:**
1. Call `/auth/login` with credentials
2. Receive token in response
3. Include in all subsequent requests

**Token Expiration:**
- Default: 7 days
- Configurable in backend `.env` (JWT_EXPIRE)

---

## 🐢 Rate Limiting

Currently disabled in development. 

**Production recommendations:**
- Implement rate limiting
- Limit login attempts
- Throttle API calls per user

---

## 📱 CORS Support

**Development:**
```
CORS_ORIGIN=http://localhost:3000
```

**Production:**
```
CORS_ORIGIN=https://yourdomain.com
```

---

**Version:** 1.0.0  
**Last Updated:** April 2026
