# 🎓 School Feedback NLP System

**Hệ thống tự động phân loại và ưu tiên xử lý phản ánh học sinh bằng NLP**

A fullstack web application for automatically classifying and prioritizing student feedback using machine learning.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Demo Credentials](#demo-credentials)
- [Documentation](#documentation)
- [Development](#development)
- [Contributing](#contributing)

---

## ✨ Features

### For Students 👨‍🎓
- 📝 **Submit Feedback** - Fill form with title, content, and category
- 📊 **View History** - See all submitted feedback with AI predictions
- 🔄 **Track Status** - Monitor feedback processing status in real-time
- 🎯 **Auto-categorization** - AI automatically categorizes feedback

### For Managers 👨‍💼
- 📈 **Dashboard** - Overview of all feedback with statistics
- 📊 **Charts** - Visual representation of feedback by category and priority
- 🔍 **Search & Filter** - Find feedback by status, priority, or keyword
- ✏️ **Update Status** - Mark feedback as pending, in-progress, resolved, or closed
- 💬 **Add Notes** - Add resolution notes to feedback
- 📋 **Batch Actions** - Export and analyze feedback data

### AI/NLP Features 🤖
- 🧹 **Text Preprocessing** - Remove emoji, special chars, normalize for Vietnamese
- 🔢 **TF-IDF Vectorization** - Convert text to numerical features
- 🎯 **Multi-class Classification** - 7 feedback categories
- ⚡ **Priority Prediction** - 4 priority levels (low, medium, high, critical)
- 📊 **Confidence Scores** - Show model prediction confidence
- ⚙️ **Multiple Models** - Logistic Regression, SVM, Naive Bayes support

---

## 🛠 Tech Stack

### Frontend
- **React 18.2** - UI framework
- **TailwindCSS 3.3** - CSS framework  
- **Vite** - Build tool
- **React Router v6** - Client-side routing
- **Axios** - HTTP client
- **Chart.js** - Data visualization

### Backend
- **Node.js 16+** - Runtime
- **Express.js** - Web framework
- **MySQL 8** - Database
- **JWT** - Authentication
- **Joi** - Input validation

### AI/NLP
- **Python 3.8+** - Language
- **Flask** - API server
- **scikit-learn** - ML models
- **NLTK & underthesea** - Vietnamese NLP
- **Pandas & NumPy** - Data processing

---

## 📁 Project Structure

```
school-feedback-nlp/
│
├── frontend/                    # React + Vite app
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── context/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
├── backend/                     # Node.js + Express API
│   ├── src/
│   │   ├── config/
│   │   ├── controllers/
│   │   ├── routes/
│   │   ├── middlewares/
│   │   ├── models/
│   │   ├── services/
│   │   └── app.js
│   ├── package.json
│   └── .env.example
│
├── ai-model/                    # Python Flask + ML models
│   ├── preprocessing/
│   ├── dataset/
│   ├── models/
│   ├── train.py
│   ├── predict.py
│   ├── app.py
│   ├── requirements.txt
│   └── .env.example
│
├── database/                    # MySQL schemas
│   ├── schema.sql
│   └── seed.sql
│
├── docs/                        # Documentation
│   ├── architecture.md
│   └── api-docs.md
│
└── README.md
```

---

## 📦 Prerequisites

- **Node.js** 16 or higher
- **Python** 3.11 or higher (*Lưu ý: 3.13 không tương thích với đề tài NLP)
- **MySQL** 8.0 or higher
- **Git** (optional)

---

## 🚀 Installation

### 1. Clone Repository

```bash
cd school-feedback-nlp
```

### 2. Database Setup

```bash
# Create database and tables
mysql -u root -p < database/schema.sql

# Seed demo data
mysql -u root -p < database/seed.sql
```

### 3. Backend Setup

```bash
cd backend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with your database credentials
# DB_HOST=localhost
# DB_USER=root
# DB_PASSWORD=your_password
# DB_NAME=school_feedback_nlp
```

### 4. AI Module Setup

```bash
cd ai-model

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Train models
python train.py

# Create .env file
cp .env.example .env
```

### 5. Frontend Setup

```bash
cd frontend

# Install dependencies  
npm install

# Create .env file
cp .env.example .env

# REACT_APP_API_URL=http://localhost:5000/api
```

---

## ▶️ Running the Application

### Terminal 1: Start Database (MySQL)

```bash
# Make sure MySQL is running
mysql -u root -p
# Or use your MySQL GUI (Workbench, etc.)
```

### Terminal 2: Start AI Module

```bash
cd ai-model

# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run Flask server
python app.py
# Server runs on http://localhost:5001
```

### Terminal 3: Start Backend

```bash
cd backend

# Install dependencies (if not done)
npm install

# Start server (development mode with nodemon)
npm run dev
# Server runs on http://localhost:5000
```

### Terminal 4: Start Frontend

```bash
cd frontend

# Install dependencies (if not done)
npm install

# Start dev server
npm run dev
# Open http://localhost:3000 in browser
```

---

## 👤 Demo Credentials

### Student Account
```
Email: student1@school.local
Password: password123
```

### Manager Account
```
Email: admin@school.local
Password: password123
```

---

## 📚 Documentation

- 📋 [Architecture Documentation](./docs/architecture.md)
- 🔌 [API Documentation](./docs/api-docs.md)
- 📖 [Backend README](./backend/README.md)
- 🎨 [Frontend README](./frontend/README.md)
- 🤖 [AI Module README](./ai-model/README.md)
- 🌐 [Dev Tunnels Setup Guide](./docs/DEV_TUNNELS_SETUP.md) - Deploy locally to internet
- 📝 [Dev Tunnels .env Examples](./docs/DEV_TUNNELS_ENV_EXAMPLES.md) - Environment configuration

---

## 💻 Development

### Backend Development

```bash
cd backend

# Start with nodemon (auto-reload)
npm run dev

# Run tests (when available)
npm test

# Check linters
npm run lint
```

### Frontend Development

```bash
cd frontend

# Start Vite dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### AI Module Development

```bash
cd ai-model

# Activate virtual environment
source venv/bin/activate

# Retrain models with new data
python train.py

# Test predictions
python predict.py

# Run Flask in debug mode
# Edit app.py: debug=True
python app.py
```

---

## 🔒 Security Features

✅ JWT-based authentication  
✅ Password hashing (SHA256)  
✅ Input validation with Joi  
✅ CORS protection  
✅ Role-based access control (RBAC)  
✅ Prepared SQL statements  
✅ Error handling without exposing sensitive info  

---

## 📊 API Overview

| Method | Endpoint | Auth | Role | Purpose |
|--------|----------|------|------|---------|
| POST | /api/auth/login | ✅ | - | User login |
| GET | /api/auth/me | ✅ | - | Get current user |
| POST | /api/feedbacks | ✅ | student | Submit feedback |
| GET | /api/feedbacks | ✅ | both | List feedbacks |
| PATCH | /api/feedbacks/:id | ✅ | manager | Update status |
| GET | /api/feedbacks/stats/overview | ✅ | manager | Get statistics |

Full API documentation: [docs/api-docs.md](./docs/api-docs.md)

---

## 🐛 Troubleshooting

### Issue: MySQL Connection Error
```
Solution: Check database credentials in backend/.env
- Ensure MySQL is running
- Verify DB_HOST, DB_USER, DB_PASSWORD
```

### Issue: AI Model Not Found
```
Solution: Run training first
cd ai-model
python train.py
```

### Issue: CORS Error
```  
Solution: Check CORS_ORIGIN in backend/.env
- Should match frontend URL (http://localhost:3000)
```

### Issue: Port Already in Use
```
Solution: Kill process on that port
- Frontend: npm run dev -- --port 3001
- Backend: PORT=5001 npm run dev
- AI: Edit ai-model/app.py -> port=5002
```

---

## 📈 Performance Optimization

- Database connection pooling
- Caching with localStorage
- Code splitting with Vite
- Lazy loading components
- Model caching in AI service
- Batch prediction support

---

## 📝 Categories & Priorities

### Feedback Categories (7)
1. **Cơ sở vật chất** (Facilities)
2. **Giáo dục** (Education)
3. **Nhân viên** (Staff)
4. **An toàn** (Safety)
5. **Hành chính** (Administration)
6. **Bạo lực học đường** (School Violence)
7. **Khác** (Others)

### Priority Levels (4)
- 🟢 **Low** - Can be addressed later
- 🟡 **Medium** - Should be addressed soon
- 🟠 **High** - Needs prompt attention
- 🔴 **Critical** - Immediate action required

---

## 📄 License

MIT License - feel free to use this project!

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📞 Support

If you encounter any issues or have questions:
1. Check the documentation in `/docs`
2. Review API docs at `docs/api-docs.md`
3. Check troubleshooting section above
4. Feel free to open an issue

---

## 🎉 Features Roadmap

- [ ] SMS notifications for urgent feedback
- [ ] Email notifications
- [ ] Advanced analytics & reports
- [ ] Feedback analytics by time period
- [ ] Export to Excel/CSV
- [ ] Multi-language support (English, Chinese, etc.)
- [ ] Mobile app (React Native)
- [ ] Real-time notifications (WebSocket)
- [ ] Admin user management
- [ ] Audit logging

---

**Last Updated:** April 2026  
**Version:** 1.0.0

---

