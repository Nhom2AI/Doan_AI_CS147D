# 🔌 API Documentation

## Base URL

```
Development: http://localhost:5000/api
Production: https://api.yourdomain.com/api
```

## Authentication

All endpoints (except `/login`) require JWT token in header:

```http
Authorization: Bearer <token>
```

---

## 1. Authentication Endpoints

### Login

**Request:**
```http
POST /auth/login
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

---

### Get Current User

**Request:**
```http
GET /auth/me
Authorization: Bearer <token>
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

---

### Logout

**Request:**
```http
POST /auth/logout
Authorization: Bearer <token>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Đăng xuất thành công",
  "data": null
}
```

---

## 2. Feedback Endpoints

### Create Feedback (Student Only)

**Request:**
```http
POST /feedbacks
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Bàn ghế lớp 10A cũ, cần thay mới",
  "content": "Xin nhà trường thay bàn ghế lớp 10A. Các bàn bị hỏng, ghế bị nát. Rất khó chịu.",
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
    "content": "Xin nhà trường thay bàn ghế lớp 10A...",
    "initial_category": "Cơ sở vật chất",
    "predicted_category": "Cơ sở vật chất",
    "predicted_priority": "low",
    "confidence_score": 0.87,
    "status": "pending",
    "created_at": "2026-04-13T12:30:00Z"
  }
}
```

---

### Get All Feedbacks

**Request:**
```http
GET /feedbacks?page=1&limit=10&status=pending&priority=high
Authorization: Bearer <token>
```

**Query Parameters:**
- `page` (int, default: 1)
- `limit` (int, default: 10)
- `status` (string, optional): `pending|in_progress|resolved|closed`
- `priority` (string, optional): `low|medium|high|critical`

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
      "content": "...",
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

---

### Get Single Feedback

**Request:**
```http
GET /feedbacks/1
Authorization: Bearer <token>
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

---

### Update Feedback Status (Manager Only)

**Request:**
```http
PATCH /feedbacks/1
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "resolved",
  "resolution_notes": "Đã cố gắng sửa chữa. Cần ngân sách cho thay mới."
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Cập nhật thành công",
  "data": {
    "id": 1,
    "status": "resolved",
    "resolution_notes": "Đã cố gắng sửa chữa...",
    "resolved_by": 7,
    "resolved_at": "2026-04-13T14:00:00Z"
  }
}
```

---

### Search Feedbacks

**Request:**
```http
GET /feedbacks/search/query?q=bàn+ghế&page=1&limit=10
Authorization: Bearer <token>
```

**Query Parameters:**
- `q` (string, required): Search keyword
- `page` (int, default: 1)
- `limit` (int, default: 10)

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

---

### Get Statistics (Manager Only)

**Request:**
```http
GET /feedbacks/stats/overview
Authorization: Bearer <token>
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

---

## 3. Health Check Endpoints

### Server Health

**Request:**
```http
GET /health
```

**Response (200):**
```json
{
  "status": "ok",
  "timestamp": "2026-04-13T14:30:00.000Z"
}
```

---

### Database Health

**Request:**
```http
GET /health/db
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

### AI Service Health

**Request:**
```http
GET /health/ai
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

## Error Handling

### Common Error Responses

**400 - Bad Request**
```json
{
  "success": false,
  "message": "Title phải ít nhất 3 ký tự",
  "errors": null
}
```

**401 - Unauthorized**
```json
{
  "success": false,
  "message": "Thiếu token xác thực",
  "errors": null
}
```

**403 - Forbidden**
```json
{
  "success": false,
  "message": "Chỉ quản lý được phép truy cập",
  "errors": null
}
```

**404 - Not Found**
```json
{
  "success": false,
  "message": "Không tìm thấy phản ánh",
  "errors": null
}
```

**500 - Server Error**
```json
{
  "success": false,
  "message": "Lỗi máy chủ nội bộ",
  "errors": null
}
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Missing/invalid token |
| 403 | Forbidden - No permission |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error |

---

## Request Examples (cURL)

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "student1@school.local",
    "password": "password123"
  }'
```

### Create Feedback
```bash
curl -X POST http://localhost:5000/api/feedbacks \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Bàn ghế cũ",
    "content": "Cần thay mới bàn ghế...",
    "initial_category": "Cơ sở vật chất"
  }'
```

### Get Feedbacks
```bash
curl http://localhost:5000/api/feedbacks?page=1&limit=10 \
  -H "Authorization: Bearer <token>"
```

---

*Last Updated: 2026*
