# 📚 Kiến Trúc Hệ Thống - Architecture

## Tổng Quan (System Overview)

```
┌─────────────────────────────────────────────────────────────────────┐
│                          SCHOOL FEEDBACK NLP                        │
│                                                                     │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐ │
│  │                  │  │                  │  │                  │ │
│  │    FRONTEND      │  │     BACKEND      │  │   AI/NLP MODULE  │ │
│  │  (React + Vite)  │  │(Express + Node)  │  │  (Python Flask)  │ │
│  │                  │  │                  │  │                  │ │
│  │ • Login          │  │ • Auth API       │  │ • Text Cleaning  │ │
│  │ • Student Portal │  │ • Feedback API   │  │ • TF-IDF Vector  │ │
│  │ • Manager Dash   │  │ • Stats API      │  │ • ML Models      │ │
│  │                  │  │ • NLP Service    │  │ • Predictions    │ │
│  └────────┬─────────┘  └────────┬─────────┘  └────────┬─────────┘ │
│           │                     │                     │            │
│           └─────────────────────┼─────────────────────┘            │
│                       HTTP/REST API                                │
│                                                                     │
│                    ┌───────────────────┐                           │
│                    │      MySQL DB     │                           │
│                    │  • Users          │                           │
│                    │  • Feedbacks      │                           │
│                    │  • Categories     │                           │
│                    │  • Logs           │                           │
│                    └───────────────────┘                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

## Kiến Trúc Chi Tiết (Detailed Architecture)

### 1. **Frontend (React + TailwindCSS)**

**Stack:**
- React 18.2
- React Router v6
- Axios for HTTP
- Chart.js for Charts
- Tailwind CSS for Styling
- Vite for bundling

**Folder Structure:**
```
frontend/
├── src/
│   ├── components/       # Reusable components
│   │   └── ProtectedRoute.jsx
│   ├── pages/            # Page components
│   │   ├── Login.jsx
│   │   ├── StudentPortal.jsx
│   │   └── ManagerDashboard.jsx
│   ├── context/          # React Context
│   │   └── AuthContext.jsx
│   ├── hooks/            # Custom hooks
│   │   └── useAuth.js
│   ├── utils/            # Utilities
│   │   └── api.js        # API calls
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── index.html
├── vite.config.js
├── tailwind.config.js
└── package.json
```

**Features:**
- ✅ Responsive UI (Mobile, Tablet, Desktop)
- ✅ Authentication with JWT
- ✅ Role-based Access Control (RBAC)
- ✅ Real-time Stats & Charts
- ✅ Search & Filter
- ✅ Modal for feedback updates

---

### 2. **Backend (Node.js + Express)**

**Stack:**
- Express.js
- MySQL2 with Promise support
- JWT for auth
- Axios for external services
- Joi for validation

**Folder Structure:**
```
backend/
├── src/
│   ├── config/           # Configuration
│   │   └── database.js
│   ├── controllers/      # Business logic
│   │   ├── authController.js
│   │   └── feedbackController.js
│   ├── routes/           # API endpoints
│   │   ├── authRoutes.js
│   │   └── feedbackRoutes.js
│   ├── middlewares/      # Express middlewares
│   │   └── authMiddleware.js
│   ├── models/           # Data models
│   │   ├── User.js
│   │   └── Feedback.js
│   ├── services/         # Business services
│   │   └── nlpService.js (calls AI API)
│   ├── utils/            # Utilities
│   │   ├── responseHandler.js
│   │   ├── validation.js
│   │   ├── jwt.js
│   │   └── hashing.js
│   └── app.js            # Express app
├── .env.example
├── package.json
└── README.md
```

**API Endpoints:**

| Method | Endpoint | Auth | Role | Description |
|--------|----------|------|------|-------------|
| POST | /api/auth/login | ❌ | - | Đăng nhập |
| GET | /api/auth/me | ✅ | - | Lấy info user |
| POST | /api/auth/logout | ✅ | - | Đăng xuất |
| POST | /api/feedbacks | ✅ | student | Gửi phản ánh |
| GET | /api/feedbacks | ✅ | all | Lấy danh sách |
| GET | /api/feedbacks/:id | ✅ | all | Chi tiết |
| PATCH | /api/feedbacks/:id | ✅ | manager | Cập nhật |
| GET | /api/feedbacks/search/query | ✅ | all | Tìm kiếm |
| GET | /api/feedbacks/stats/overview | ✅ | manager | Thống kê |

**Features:**
- ✅ JWT Authentication
- ✅ Role-based Authorization
- ✅ Input Validation
- ✅ Error Handling
- ✅ Database Query Optimization
- ✅ Connection pooling

---

### 3. **AI/NLP Module (Python)**

**Stack:**
- Flask for API server
- scikit-learn for ML models
- NLTK & underthesea for Vietnamese NLP
- Pandas & NumPy for data handling

**Folder Structure:**
```
ai-model/
├── preprocessing/        # Text preprocessing
│   ├── __init__.py
│   └── cleaner.py        # TextCleaner class
├── dataset/             # Training data
│   ├── __init__.py
│   └── dataset.py       # TRAINING_DATA
├── models/              # Saved models (generated after train)
│   ├── tfidf_category.pkl
│   ├── model_category.pkl
│   ├── tfidf_priority.pkl
│   ├── model_priority.pkl
│   └── metadata.pkl
├── utils/               # Utilities (optional)
├── train.py             # Training script
├── predict.py           # Prediction module
├── app.py               # Flask API server
├── requirements.txt
└── .env.example
```

**Python Pipeline:**

```
Input Text
    ↓
[TextCleaner]
  • Remove emoji
  • Remove special chars
  • Normalize whitespace
  • Lowercase
    ↓
[Tokenization]
  • Vietnamese word tokenization
    ↓
[TF-IDF Vectorization]
  • Convert to feature vectors
    ↓
[ML Models]
  1. Category: Logistic Regression
  2. Priority: SVM with RBF kernel
    ↓
Output
{
  "category": "...",
  "priority": "...",
  "confidence": 0.87
}
```

**Models:**
- **Baseline:** Rule-based (could be implemented)
- **Category Classification:** Logistic Regression (7 classes)
- **Priority Prediction:** SVM (4 classes: low, medium, high, critical)

**API Endpoints:**
- `GET /health` - Health check
- `POST /api/predict` - Single prediction
- `POST /api/predict-batch` - Batch predictions
- `GET /api/categories` - Available categories
- `GET /api/priorities` - Available priorities

---

### 4. **Database (MySQL)**

**Schema:**

```sql
users
├── id (PK)
├── email (UNIQUE)
├── password (hashed)
├── full_name
├── role (student/manager)
├── student_id
├── class
└── is_active

feedbacks
├── id (PK)
├── student_id (FK → users)
├── title
├── content
├── initial_category
├── predicted_category (by AI)
├── predicted_priority (by AI)
├── confidence_score
├── status (pending/in_progress/resolved/closed)
├── resolution_notes
├── resolved_by (FK → users)
├── resolved_at
├── created_at
└── updated_at

categories
├── id (PK)
├── name (UNIQUE)
├── description
└── color

activity_logs
├── id (PK)
├── user_id (FK)
├── action
├── feedback_id (FK)
├── old_value
├── new_value
└── created_at
```

---

## Luồng Xử Lý (Processing Flow)

### A. Học Sinh Gửi Phản Ánh

```
Frontend (React)
    |
    ├─→ Form: Title + Content
    |
    ↓
Backend (Express)
    |
    ├─→ Validate input
    ├─→ Insert into database
    ├─→ Call AI Service
    |
    ↓
AI Module (Python)
    |
    ├─→ Preprocess text
    ├─→ Vectorize with TF-IDF
    ├─→ Predict category & priority
    ├─→ Return { category, priority, confidence }
    |
    ↓
Backend
    |
    ├─→ Update feedback with AI prediction
    ├─→ Return response to frontend
    |
    ↓
Frontend
    |
    └─→ Show success message
```

### B. Quản Lý Xem & Xử Lý Phản Ánh

```
Manager Dashboard (React)
    |
    ├─→ Load feedbacks with pagination
    ├─→ Filter by status/priority
    ├─→ Display charts & statistics
    |
    ↓
User selects a feedback
    |
    ├─→ Show modal with details
    ├─→ Update status + resolution notes
    |
    ↓
Backend
    |
    ├─→ Update database
    ├─→ Log activity
    |
    ↓
Frontend
    |
    └─→ Refresh list
```

---

## Technology Stack Summary

| Layer | Technology | Version |
|-------|-----------|---------|
| **Frontend** | React | 18.2 |
| | TailwindCSS | 3.3 |
| | Vite | 4.4 |
| **Backend** | Node.js | 16+ |
| | Express | 4.18 |
| | MySQL2 | 3.2 |
| **AI/NLP** | Python | 3.8+ |
| | Flask | 2.3 |
| | scikit-learn | 1.3 |
| | NLTK | 3.8 |
| **DevOps** | Docker | (Optional) |

---

## Deployment Considerations

1. **Environment Variables:** Use .env files
2. **CORS:** Configure for cross-origin requests
3. **Database:** MySQL connection pooling
4. **AI Service:** Should be always running
5. **Security:**
   - Hash passwords with SHA256
   - Validate JWT tokens
   - Sanitize inputs
   - Use CORS properly
6. **Scalability:**
   - Add database indexes
   - Implement caching
   - Use message queues for async tasks

---

## Performance Optimization

- **Frontend:**
  - Code splitting with Vite
  - Lazy loading components
  - Image optimization
  - Caching with localStorage

- **Backend:**
  - Database connection pooling
  - Query optimization with indexes
  - Response compression
  - Rate limiting

- **AI Module:**
  - Model caching
  - Batch prediction support
  - Vectorizer caching

---

## Security Measures

✅ JWT-based authentication
✅ Password hashing (SHA256)
✅ Input validation with Joi
✅ CORS protection
✅ Role-based access control
✅ Database parameterized queries
✅ Error handling without exposing sensitive info

---

*Last Updated: 2026*
