# 🔧 Backend API Server

Node.js + Express API server for School Feedback NLP system.

---

## 📋 Quick Start

```bash
# Install dependencies
npm install

# Setup environment
cp .env.example .env

# Start server (development)
npm run dev

# Start server (production)
npm start
```

**Server runs on:** `http://localhost:5000`

---

## 📁 Project Structure

```
backend/
├── src/
│   ├── config/
│   │   └── database.js          # MySQL connection pool
│   │
│   ├── controllers/             # Request handlers
│   │   ├── authController.js    # Login, getMe, logout
│   │   └── feedbackController.js # Feedback CRUD
│   │
│   ├── routes/                  # API route definitions
│   │   ├── authRoutes.js        # Auth endpoints
│   │   └── feedbackRoutes.js    # Feedback endpoints
│   │
│   ├── middlewares/             # Express middlewares
│   │   └── authMiddleware.js    # JWT verification, RBAC
│   │
│   ├── models/                  # Data access layer
│   │   ├── User.js              # User queries
│   │   └── Feedback.js          # Feedback queries
│   │
│   ├── services/                # Business logic
│   │   └── nlpService.js        # AI service client
│   │
│   ├── utils/                   # Utilities
│   │   ├── responseHandler.js   # API response format
│   │   ├── validation.js        # Joi schemas
│   │   ├── jwt.js               # Token generation
│   │   └── hashing.js           # Password hashing
│   │
│   ├── app.js                   # Express app
│   └── index.js                 # Entry point
│
├── package.json
├── .env.example
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Node.js 16+
- MySQL 8.0+
- npm or yarn

### Setup Steps

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Create `.env` file**
   ```bash
   cp .env.example .env
   ```

3. **Configure database connection**
   ```env
   # .env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=school_feedback_nlp
   ```

4. **Initialize database** (if not already done)
   ```bash
   mysql -u root -p < ../database/schema.sql
   mysql -u root -p < ../database/seed.sql
   ```

5. **Configure other environment variables**
   ```env
   # Auth
   JWT_SECRET=your_secret_key_here
   JWT_EXPIRE=7d
   
   # Server
   PORT=5000
   NODE_ENV=development
   
   # AI Service
   AI_SERVICE_URL=http://localhost:5001
   AI_SERVICE_TIMEOUT=30000
   
   # CORS
   CORS_ORIGIN=http://localhost:3000
   ```

---

## ▶️ Running

### Development Mode (with auto-reload)
```bash
npm run dev
```
Uses `nodemon` to automatically restart on file changes.

### Production Mode
```bash
npm start
```

### Check Health
```bash
curl http://localhost:5000/health
```

---

## 🔌 API Endpoints

### Authentication

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/login` | ✅ | Login with email/password |
| GET | `/api/auth/me` | ✅ | Get current user info |
| POST | `/api/auth/logout` | ✅ | Logout (client-side) |

### Feedback Management

| Method | Endpoint | Auth | Role | Description |
|--------|----------|------|------|-------------|
| POST | `/api/feedbacks` | ✅ | student | Create feedback |
| GET | `/api/feedbacks` | ✅ | all | Get feedbacks list |
| GET | `/api/feedbacks/:id` | ✅ | all | Get single feedback |
| PATCH | `/api/feedbacks/:id` | ✅ | manager | Update status |
| GET | `/api/feedbacks/search/query` | ✅ | all | Search feedbacks |
| GET | `/api/feedbacks/stats/overview` | ✅ | manager | Get statistics |

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Server health |
| GET | `/health/db` | Database connection |
| GET | `/health/ai` | AI service status |

---

## 📝 Authentication

All endpoints (except `/auth/login`) require JWT token in the `Authorization` header:

```http
Authorization: Bearer <token>
```

**Token Format:**
- Payload contains: `user_id`, `role`
- Expiry: 7 days (configurable)
- Secret: `JWT_SECRET` from `.env`

---

## 🛡️ Authorization

### Roles

- **student** - Can only see own feedback, create new feedback
- **manager** - Can see all feedback, update statuses, view statistics

### Middleware

```javascript
// Check if authenticated
authMiddleware

// Check if student role
studentOnly

// Check if manager role  
managerOnly
```

---

## 📝 Request/Response Format

### Success Response (200/201)
```json
{
  "success": true,
  "message": "Thành công",
  "data": { /* response data */ }
}
```

### Error Response (4xx/5xx)
```json
{
  "success": false,
  "message": "Error description",
  "errors": null
}
```

---

## 🧪 Testing Accounts

### Student
```
Email: student1@school.local
Password: password123
```

### Manager
```
Email: admin@school.local  
Password: password123
```

Login to get JWT token:
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "student1@school.local",
    "password": "password123"
  }'
```

---

## 📊 Database Schema

### users table
```sql
- id (int, PK)
- email (varchar, unique)
- password (varchar, hashed)
- full_name (varchar)
- role (enum: student, manager)
- student_id (varchar, unique)
- class (varchar)
- is_active (boolean)
- created_at, updated_at (timestamp)
```

### feedbacks table
```sql
- id (int, PK)
- student_id (int, FK → users.id)
- title (varchar)
- content (text)
- initial_category (varchar)
- predicted_category (varchar)
- predicted_priority (enum)
- confidence_score (float 0-1)
- status (enum: pending, in_progress, resolved, closed)
- resolution_notes (text)
- resolved_by (int, FK → users.id)
- resolved_at (timestamp)
- created_at, updated_at (timestamp)
```

---

## 🔄 Feedback Processing Flow

```
1. Student submits feedback
   ↓
2. Backend validates input (Joi)
   ↓
3. Insert into database
   ↓
4. Call AI/NLP service (Python Flask)
   ↓
5. Receive prediction (category, priority, confidence)
   ↓
6. Update feedback with prediction
   ↓
7. Return to frontend
```

---

## 🤖 AI Service Integration

### Communication

Backend calls Python Flask API for predictions:

```javascript
// nlpService.js
POST http://localhost:5001/api/predict
{
  "text": "Bàn ghế lớp 10A cũ, cần thay mới"
}

Response:
{
  "category": "Cơ sở vật chất",
  "priority": "low",
  "confidence": 0.87
}
```

### Error Handling

If AI service unavailable, use default values:
```javascript
{
  category: "Khác",
  priority: "medium",
  confidence: 0.5
}
```

---

## 📊 Database Queries

### Get user with feedback stats
```sql
SELECT u.*, 
  COUNT(f.id) as feedback_count
FROM users u
LEFT JOIN feedbacks f ON u.id = f.student_id
WHERE u.id = ?
GROUP BY u.id;
```

### Search feedbacks with student info
```sql
SELECT f.*, u.full_name, u.email
FROM feedbacks f
JOIN users u ON f.student_id = u.id
WHERE f.title LIKE ? OR f.content LIKE ?
ORDER BY f.created_at DESC;
```

### Statistics query
```sql
SELECT 
  status, COUNT(*) as count
FROM feedbacks
GROUP BY status;
```

---

## 🔐 Security Best Practices

✅ **Input Validation** - Joi schemas for all inputs  
✅ **Password Hashing** - SHA256 (consider upgrading to bcrypt)  
✅ **JWT Tokens** - Signed with secret key  
✅ **CORS** - Whitelist specific origins  
✅ **Error Handling** - No sensitive info in errors  
✅ **Database** - Parameterized queries (MySQL2)  
✅ **Rate Limiting** - Consider adding in production  

---

## 🐛 Debugging

### Enable Verbose Logging

```javascript
// In app.js
if (process.env.NODE_ENV === 'development') {
  app.use(morgan('dev'));
}
```

### Database Debugging

```javascript
// config/database.js
Connection.on('error', (err) => {
  console.error('DB Error:', err);
});
```

### JWT Debugging

```bash
# Decode JWT token
node -e "console.log(JSON.parse(Buffer.from(token.split('.')[1], 'base64').toString()))"
```

---

## 📈 Performance Tips

1. **Database Indexes**
   - Email in users table
   - student_id in feedbacks
   - status in feedbacks

2. **Connection Pooling**
   - MySQL2 with 10 connection limit
   - Reuse connections

3. **Caching**
   - Cache category list
   - Cache frequent queries

4. **Pagination**
   - Default limit: 10 per page
   - Max limit: 100

---

## 🚀 Deployment

### Production Checklist

- [ ] Set `NODE_ENV=production`
- [ ] Use strong `JWT_SECRET`
- [ ] Setup `.env` file with production values
- [ ] Use `npm start` (not `npm run dev`)
- [ ] Enable HTTPS
- [ ] Setup proper logging
- [ ] Monitor database connections
- [ ] Configure CORS for frontend domain
- [ ] Setup PM2 or similar process manager

### PM2 Setup

```bash
npm install -g pm2

# Start with PM2
pm2 start src/app.js --name "school-feedback-api"

# Auto-restart on boot
pm2 startup
pm2 save
```

---

## 📚 Dependencies

### Main Dependencies
- `express` - Web framework
- `mysql2` - MySQL driver  
- `jsonwebtoken` - JWT auth
- `joi` - Input validation
- `axios` - HTTP client
- `cors` - CORS support
- `dotenv` - Environment variables

### Dev Dependencies
- `nodemon` - Auto-restart
- `eslint` - Code linting

---

## 🔧 Configuration

All configuration is via `.env` file. See `.env.example` for full list.

### Key Settings

```env
# Database
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=school_feedback_nlp

# Authentication
JWT_SECRET=your_secret_key
JWT_EXPIRE=7d

# Server
PORT=5000
NODE_ENV=development
API_BASE_URL=http://localhost:5000/api

# External Services
AI_SERVICE_URL=http://localhost:5001
AI_SERVICE_TIMEOUT=30000

# CORS
CORS_ORIGIN=http://localhost:3000

# Logging
LOG_LEVEL=debug
```

---

## 📖 Additional Resources

- [Express Documentation](https://expressjs.com/)
- [MySQL2 Documentation](https://github.com/sidorares/node-mysql2)
- [JWT Documentation](https://jwt.io/)
- [Joi Validation](https://joi.dev/)

---

**Version:** 1.0.0  
**Last Updated:** April 2026
