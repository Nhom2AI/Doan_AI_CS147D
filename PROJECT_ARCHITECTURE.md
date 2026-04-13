# 📐 School Feedback NLP - Kiến Trúc & Flow Toàn Hệ Thống

## 📋 Mục Lục
1. [Cấu Trúc Thư Mục](#cấu-trúc-thư-mục)
2. [Mô Tả Từng Module](#mô-tả-từng-module)
3. [Chi Tiết Từng Thư Mục](#chi-tiết-từng-thư-mục)
4. [Flow Hoạt Động Tổng Thể](#flow-hoạt-động-tổng-thể)
5. [Flow Chi Tiết Từng Feature](#flow-chi-tiết-từng-feature)
6. [Công Nghệ & Stack](#công-nghệ--stack)

---

## 🗂️ Cấu Trúc Thư Mục

```
school-feedback-nlp/
├── frontend/                 # React app - Giao diện người dùng
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Page components (Dashboard, Login, etc)
│   │   ├── context/        # React Context (Auth state)
│   │   ├── hooks/          # Custom hooks
│   │   ├── utils/          # Utilities (API client, helpers)
│   │   ├── App.jsx         # Main app component
│   │   ├── main.jsx        # Vite entry point
│   │   └── index.css       # Global styles
│   ├── public/             # Static files
│   ├── package.json        # Dependencies
│   └── .env                # Frontend config
│
├── backend/                 # Express.js API server
│   ├── src/
│   │   ├── main.js         # Entry point
│   │   ├── app.js          # Express app setup (Routes, CORS, Middleware)
│   │   ├── routes/         # API routes (/api/auth, /api/feedback, etc)
│   │   ├── controllers/    # Request handlers
│   │   ├── models/         # Database models (User, Feedback, etc)
│   │   ├── services/       # Business logic
│   │   ├── middlewares/    # Auth, validation, error handling
│   │   ├── utils/          # JWT, helpers
│   │   └── config/         # Database config
│   ├── package.json
│   └── .env                # Backend config
│
├── ai-model/               # Python AI/NLP service
│   ├── app.py             # Flask service API
│   ├── train.py           # Model training script
│   ├── predict.py         # Model prediction API
│   ├── models/            # Trained models (.pkl, .joblib)
│   ├── dataset/           # Training data
│   │   └── dataset.py     # Dataset preparation
│   ├── preprocessing/     # Text preprocessing
│   ├── utils/             # Helper functions
│   ├── requirements.txt   # Python dependencies
│   └── .env               # AI service config
│
├── database/              # Database files & migration
│   ├── seed.sql          # Sample data
│   └── schema.sql        # Database structure
│
├── docs/                  # Documentation
│   ├── DEV_TUNNELS_*.md  # Tunnel deployment guides
│   └── ...
│
└── README.md              # Project overview
```

---

## 🎯 Mô Tả Từng Module

### 🎨 **Frontend (React + Vite)**
**Vai trò:** Giao diện người dùng, tương tác người dùng

**Chức năng chính:**
- ✅ Login/Register user
- ✅ Student dashboard - Gửi feedback
- ✅ Manager dashboard - Xem feedback, analytics
- ✅ Quản lý dữ liệu feedback

**Framework:** React 18.2, Vite, TailwindCSS
**Port:** 3000

---

### ⚙️ **Backend (Express.js)**
**Vai trò:** API server, xử lý logic, kết nối database

**Chức năng chính:**
- ✅ Xác thực user (JWT)
- ✅ Quản lý user, feedback
- ✅ Gọi AI service để phân tích sentiment
- ✅ Trả dữ liệu cho frontend

**Framework:** Express.js, Node.js
**Database:** MySQL
**Port:** 5000

---

### 🤖 **AI Service (Python + Flask)**
**Vai trò:** Xử lý NLP, phân tích sentiment, phân loại feedback

**Chức năng chính:**
- ✅ Huấn luyện mô hình (train.py)
- ✅ Dự đoán sentiment của feedback
- ✅ Trả kết quả về backend

**Framework:** Python Flask, scikit-learn, NLP
**Port:** 5001

---

## 📁 Chi Tiết Từng Thư Mục

### 📂 **Frontend Structure**

```
frontend/src/
├── components/           # Reusable UI building blocks
│   ├── Navigation.jsx   # Header/Navbar
│   ├── Card.jsx        # Reusable card UI
│   ├── Form.jsx        # Form components
│   └── ...
│
├── pages/               # Full page components
│   ├── Login.jsx       # Login page
│   ├── Register.jsx    # Register page
│   ├── StudentDashboard.jsx  # Student portal
│   ├── ManagerDashboard.jsx  # Manager portal
│   └── Feedback.jsx    # Feedback detail page
│
├── context/            # React Context API
│   └── AuthContext.jsx # User authentication state
│
├── hooks/              # Custom React hooks
│   ├── useAuth.js     # Auth context hook
│   └── useFetch.js    # Data fetching hook
│
├── utils/              # Utility functions
│   └── api.js         # ⭐ Axios API client (auto-detect backend URL)
│
├── App.jsx            # Main component with routing
├── main.jsx           # Vite entry point
└── index.css          # Global styles (TailwindCSS)
```

#### 🔑 **Key Files:**

**`utils/api.js`** - API Client
```javascript
// Tự động nhận diện backend URL từ browser location
// localhost:3000 → localhost:5000/api
// tunnel.ms:3000 → tunnel.ms:5000/api

const getAPIBaseURL = () => {
  const protocol = window.location.protocol;  // http: hoặc https:
  const hostname = window.location.hostname;   // localhost hoặc tunnel.ms
  return `${protocol}//${hostname}:5000/api`;
};
```

**`context/AuthContext.jsx`** - Auth State
```javascript
// Quản lý trạng thái login
// Lưu token vào localStorage
// Cung cấp user info cho toàn app
```

---

### 📂 **Backend Structure**

```
backend/src/
├── app.js              # Express app chính
│                      # - Cấu hình CORS
│                      # - Cấu hình Middleware
│                      # - Mount routes
│
├── main.js            # Entry point - start server
│
├── routes/            # API routes (định tuyến)
│   ├── authRoutes.js  # POST /api/auth/login, /api/auth/register
│   ├── feedbackRoutes.js # GET/POST /api/feedback
│   ├── userRoutes.js  # GET /api/users
│   └── ...
│
├── controllers/       # Request handlers (xử lý logic)
│   ├── authController.js  # Login, register logic
│   ├── feedbackController.js # Feedback CRUD
│   └── ...
│
├── models/           # Database connection
│   ├── User.js      # User database model
│   ├── Feedback.js  # Feedback database model
│   └── ...
│
├── services/         # Business logic
│   ├── userService.js # Xử lý user logic
│   ├── feedbackService.js # Xử lý feedback logic
│   ├── aiService.js   # ⭐ Gọi AI service để phân tích
│   └── ...
│
├── middlewares/      # Express middleware
│   ├── authMiddleware.js # Kiểm tra JWT token
│   ├── errorHandler.js   # Xử lý lỗi
│   ├── validation.js     # Kiểm tra dữ liệu input
│   └── cors.js          # CORS configuration
│
├── utils/            # Tiện ích
│   ├── jwt.js        # JWT sign/verify
│   └── helpers.js    # Helper functions
│
└── config/           # Cấu hình
    └── database.js   # MySQL connection config
```

#### 🔑 **Key Files:**

**`app.js`** - Express app setup
```javascript
// CORS: Dynamic origin validation (cho tunnel support)
// Middleware: Parse JSON, Auth, Error handling
// Routes: Mount /api/auth, /api/feedback, etc
```

**`routes/authRoutes.js`** - Login endpoint
```javascript
POST /api/auth/login
  Input: { email, password }
  Output: { success: true, token: "jwt..." }
```

**`services/aiService.js`** - AI integration
```javascript
// Gọi AI service (port 5001)
// Gửi feedback text
// Nhận sentiment result
```

---

### 📂 **AI Service Structure**

```
ai-model/
├── app.py            # Flask server chính
│                    # - Endpoint: POST /predict
│                    # - Nhận text, trả sentiment
│
├── train.py         # Training script
│                    # - Load dataset
│                    # - Huấn luyện model
│                    # - Save model (.joblib)
│
├── predict.py       # Prediction script
│                    # - Load trained model
│                    # - Predict sentiment
│
├── models/          # Thư mục lưu trained models
│   ├── model.joblib # Trained NLP model
│   └── ...
│
├── dataset/         # Training data
│   ├── dataset.py   # Prepare dataset
│   └── data.csv     # Training data
│
├── preprocessing/   # Text preprocessing
│   └── text_preprocess.py # Clean, tokenize text
│
├── utils/           # Utilities
│   └── helpers.py   # Helper functions
│
└── requirements.txt # Python dependencies
```

#### 🔑 **Key Files:**

**`app.py`** - Flask API
```python
@app.route('/predict', method='POST')
def predict():
  text = request.json['text']
  sentiment = model.predict(text)  # 'positive', 'negative', 'neutral'
  return { 'sentiment': sentiment, 'confidence': score }
```

**`train.py`** - Model training
```python
# Load dataset
# Preprocess text
# Train NLP model
# Save to models/model.joblib
```

---

## 🔄 Flow Hoạt Động Tổng Thể

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER BROWSER                                  │
│              (http://localhost:3000)                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  FRONTEND (React)                               │
│              Port: 3000                                          │
│  ┌──────────────────────────────────────────┐                  │
│  │ Pages (Login, Dashboard, Feedback)       │                  │
│  │ Components (Navbar, Cards, Forms)        │                  │
│  │ State (AuthContext, localStorage token)  │                  │
│  └──────────────────────────────────────────┘                  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP Request (Axios)
                         │ auto-detect: localhost:5000/api
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  BACKEND (Express.js)                           │
│              Port: 5000                                          │
│  ┌──────────────────────────────────────────┐                  │
│  │ POST /api/auth/login                     │                  │
│  │ GET /api/feedback                        │                  │
│  │ POST /api/feedback (với gửi AI service)  │                  │
│  │ ...                                       │                  │
│  └──────────────────────────────────────────┘                  │
│         ▼                           ▼                            │
│    ┌─────────┐                ┌──────────────┐                │
│    │ MySQL   │                │ AI Service   │                │
│    │Database │                │ (Port 5001)  │                │
│    └─────────┘                └──────────────┘                │
└────────────────────────┬──────────────────────────────────────┘
                         │ JSON Response
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                  FRONTEND (React)                               │
│  - Update state from response                                   │
│  - Re-render UI with new data                                   │
│  - Show results to user                                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎬 Flow Chi Tiết Từng Feature

### 1️⃣ **LOGIN Flow**

```
┌────────────┐
│   USER     │
└──────┬─────┘
       │
       ├─ Truy cập: http://localhost:3000/login
       │
       ▼
┌──────────────────────────────────────┐
│ Frontend - Login Page                │
│ - Input email, password              │
│ - Click "Login" button               │
└──────┬───────────────────────────────┘
       │
       ├─ Validate input (regex email)
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Frontend - api.js                                             │
│ POST http://localhost:5000/api/auth/login                   │
│ Body: { email, password }                                    │
│ Header: { Content-Type: application/json }                  │
└──────┬───────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Backend - authRoutes.js                                       │
│ POST /api/auth/login                                          │
└──────┬───────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Backend - authController.js (login handler)                  │
│ - Query MySQL: SELECT * FROM users WHERE email = ?          │
│ - Compare password (SHA256)                                  │
│ - If match → call jwt.sign(payload)                         │
└──────┬───────────────────────────────────────────────────────┘
       │ Success (token generate)
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Backend Response                                              │
│ {                                                             │
│   success: true,                                             │
│   token: "eyJhbGciOiJIUzI1NiIs...",                         │
│   user: { id, email, role }                                 │
│ }                                                             │
└──────┬───────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Frontend - AuthContext                                        │
│ - Save token to localStorage                                 │
│ - Update auth state (setUser, setToken)                     │
│ - Redirect to /dashboard                                     │
└──────┬───────────────────────────────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│ Browser                                                        │
│ - Display Dashboard                                           │
│ - User logged in ✅                                           │
└──────────────────────────────────────────────────────────────┘
```

**JWT Token được sử dụng:**
- Lưu trong `localStorage.token`
- Khi gọi API: thêm header `Authorization: Bearer <token>`
- Backend verify token bằng JWT_SECRET

---

### 2️⃣ **SUBMIT FEEDBACK Flow**

```
┌─────────────────┐
│    STUDENT      │
└────────┬────────┘
         │
         ├─ Vào Student Dashboard
         │
         ▼
┌─────────────────────────────────────┐
│ Frontend - StudentDashboard.jsx     │
│ - Form submit feedback              │
│ - Input: title, comment, rating     │
│ - Click "Submit"                    │
└────────┬────────────────────────────┘
         │
         ├─ Validate form data
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Frontend - api.js (with token)                              │
│ POST http://localhost:5000/api/feedback                    │
│ Body: { title, comment, rating }                           │
│ Header: { Authorization: "Bearer <token>" }                │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Backend - authMiddleware                                     │
│ ✅ Verify token: jwt.verify(token, JWT_SECRET)             │
│    - Decode token → get user ID                             │
│    - Continue to next handler                               │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Backend - feedbackController                                │
│ - Get user ID from token                                    │
│ - Save feedback to MySQL                                    │
│ - Call AI Service:                                          │
│     POST http://localhost:5001/predict                     │
│     Body: { text: comment }                                 │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ AI Service (Python Flask)                                   │
│ - Receive: { text: "Great service!" }                       │
│ - Load trained model                                        │
│ - Preprocess text                                           │
│ - Predict sentiment                                         │
│ - Return: { sentiment: "positive", confidence: 0.95 }      │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Backend - feedbackController                                │
│ - Update feedback: sentiment = "positive"                   │
│ - Save to MySQL (INSERT INTO feedback...)                   │
│ - Return response                                           │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Frontend Response                                            │
│ {                                                            │
│   success: true,                                            │
│   message: "Feedback submitted",                            │
│   feedback: { id, sentiment, rating, ... }                 │
│ }                                                            │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│ Frontend - StudentDashboard                                 │
│ - Update state                                              │
│ - Show success message                                      │
│ - Refresh feedback list                                     │
└─────────────────────────────────────────────────────────────┘
```

---

### 3️⃣ **MANAGER VIEW ANALYTICS Flow**

```
┌──────────────┐
│   MANAGER    │
└────┬─────────┘
     │
     ├─ Vào Manager Dashboard
     │
     ▼
┌──────────────────────────────────┐
│ Frontend - ManagerDashboard.jsx  │
│ - Display feedback list          │
│ - Show analytics charts          │
│ - Filter, search feedback        │
└────┬─────────────────────────────┘
     │
     ├─ On component mount (useEffect):
     │  GET http://localhost:5000/api/feedback
     │  (with Authorization token)
     │
     ▼
┌──────────────────────────────────────────────────────────┐
│ Backend - feedbackController (get all)                   │
│ - Verify token                                           │
│ - Check user role == "manager"                           │
│ - Query MySQL: SELECT * FROM feedback                   │
│ - Calculate stats:                                       │
│   • Total feedback                                       │
│   • Positive/Negative/Neutral count                      │
│   • Average rating                                       │
└────┬───────────────────────────────────────────────────┘
     │
     ▼
┌──────────────────────────────────────────────────────────┐
│ Backend Response                                          │
│ {                                                         │
│   feedbacks: [                                           │
│     { id, title, comment, sentiment, rating, user_id }  │
│   ],                                                      │
│   stats: {                                               │
│     total: 45,                                           │
│     positive: 30,                                        │
│     negative: 8,                                         │
│     neutral: 7                                           │
│   }                                                       │
│ }                                                         │
└────┬───────────────────────────────────────────────────┘
     │
     ▼
┌──────────────────────────────────────────────────────────┐
│ Frontend - Update State                                  │
│ - setState(feedbacks)                                    │
│ - setState(stats)                                        │
│ - Render feedback table                                  │
│ - Render analytics charts                                │
└──────────────────────────────────────────────────────────┘
```

---

## 🛠️ Công Nghệ & Stack

### **Frontend**
| Công Nghệ | Phiên Bản | Mục Đích |
|-----------|----------|---------|
| React | 18.2+ | UI Framework |
| Vite | Latest | Build tool (hot reload, fast) |
| Axios | Latest | HTTP client |
| React Router | v6 | Client-side routing |
| TailwindCSS | Latest | Styling |
| Context API | Built-in | State management (Auth) |

### **Backend**
| Công Nghệ | Phiên Bản | Mục Đích |
|-----------|----------|---------|
| Express.js | 4.x | Web framework |
| Node.js | 16+ | Runtime |
| MySQL | 5.7+ | Database |
| JWT | Latest | Authentication token |
| Joi | Latest | Input validation |
| Dotenv | Latest | Environment config |
| Axios | Latest | Call AI service |

### **AI Service**
| Công Nghệ | Phiên Bản | Mục Đích |
|-----------|----------|---------|
| Python | 3.8+ | Language |
| Flask | 2.x | Web framework |
| scikit-learn | Latest | NLP/ML |
| NLTK | Latest | Text processing |
| joblib | Latest | Model serialization |
| numpy/pandas | Latest | Data processing |

---

## 🔐 Security Features

### **Authentication**
```
1. User nhập email + password
2. Backend hash password (SHA256) → so sánh với DB
3. Token JWT được issue với expiry time
4. Token lưu ở localStorage (frontend)
5. Mỗi API request attach token vào header
6. Backend verify token trước xử lý request
```

### **Authorization**
```
- Student role: Chỉ view/submit feedback của họ
- Manager role: View tất cả feedback + analytics
- Admin role: Full access (nếu có)
```

### **CORS (Dev Tunnels Support)**
```javascript
Backend CORS config:
- Allow localhost:3000 (dev)
- Auto-allow *.devtunnels.ms (tunnel)
- Override với env var CORS_ORIGIN
```

---

## 🚀 Deployment

### **Development Mode**
```bash
# Terminal 1 - Frontend
cd frontend && npm run dev
# → http://localhost:3000

# Terminal 2 - Backend
cd backend && npm run dev
# → http://localhost:5000/api

# Terminal 3 - AI Service
cd ai-model && python app.py
# → http://localhost:5001/predict
```

### **Production Mode (Static Build)**
```bash
# Build frontend
cd frontend && npm run build
# → Creates dist/ folder with static files

# Serve via backend (Express static)
# Backend serves dist/ folder + API routes
# Single port: 5000
```

### **Dev Tunnels (Public Access)**
```
Frontend URL: https://rzr3xpmc-3000.asse.devtunnels.ms
Backend URL: https://rzr3xpmc-5000.asse.devtunnels.ms/api
AI Service: https://rzr3xpmc-5001.asse.devtunnels.ms/predict

Frontend auto-detect: Gửi request về cùng tunnel hostname
```

---

## 📊 Database Schema (Simplified)

```sql
-- Users Table
CREATE TABLE users (
  id INT PRIMARY KEY,
  email VARCHAR(255) UNIQUE,
  password_hash VARCHAR(255),
  role ENUM('student', 'manager', 'admin'),
  name VARCHAR(255),
  created_at TIMESTAMP
);

-- Feedback Table
CREATE TABLE feedback (
  id INT PRIMARY KEY,
  user_id INT FOREIGN KEY,
  title VARCHAR(255),
  comment TEXT,
  rating INT (1-5),
  sentiment ENUM('positive', 'negative', 'neutral'),
  created_at TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);
```

---

## 🎓 Học Thêm

- **Frontend Flow**: Xem `frontend/src/utils/api.js` - Auto-detect API URL
- **Backend Setup**: Xem `backend/src/app.js` - CORS & Middleware
- **Auth Logic**: Xem `backend/src/utils/jwt.js` - JWT sign/verify
- **AI Integration**: Xem `backend/src/services/aiService.js` - Call AI service

---

**Created:** 2026-04-13  
**Status:** ✅ Production Ready with Dev Tunnels Support
