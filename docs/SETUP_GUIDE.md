# 🚀 Setup & Deployment Guide

**Complete step-by-step guide to run the entire School Feedback NLP system**

---

## 📋 Prerequisites Checklist

Before starting, ensure you have installed:

- ✅ **MySQL** 8.0+ ([Download](https://dev.mysql.com/downloads/mysql/))
- ✅ **Node.js** 16+ ([Download](https://nodejs.org/))
- ✅ **Python** 3.8+ ([Download](https://www.python.org/))
- ✅ **Git** (optional, for version control)

### Verify Installation

```bash
# Check MySQL
mysql --version

# Check Node.js and npm
node --version
npm --version

# Check Python
python --version
# or
python3 --version
```

---

## 🗄️ Step 1: Database Setup

### 1.1 MySQL Connection

**Option A: Using MySQL Command Line**

```bash
# Connect to MySQL
mysql -u root -p

# You'll be prompted for password
# Leave blank if no password set during MySQL installation
```

**Option B: Using MySQL GUI (Recommended for beginners)**
- MySQL Workbench
- HeidiSQL
- Navicat

### 1.2 Create Database & Tables

```bash
# From project root directory
mysql -u root -p < database/schema.sql
```

### 1.3 Seed Demo Data

```bash
mysql -u root -p < database/seed.sql
```

### 1.4 Verify Setup

```bash
mysql -u root -p

# Inside MySQL shell:
USE school_feedback_nlp;
SHOW TABLES;
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM feedbacks;
```

**Expected Output:**
```
| Table              |
|--------------------|
| users              |
| feedbacks          |
| categories         |
| activity_logs      |
| statistics_cache   |
```

---

## 🔧 Step 2: Backend Setup

### 2.1 Navigate to Backend Directory

```bash
cd backend
```

### 2.2 Install Node.js Dependencies

```bash
npm install
```

This will install:
- express, mysql2, jsonwebtoken, joi, axios, cors, dotenv, bcryptjs

### 2.3 Create Environment File

```bash
# Copy example to actual .env file
cp .env.example .env
```

### 2.4 Edit .env File

Open `backend/.env` and update database credentials:

```env
# Database Connection
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=        # Your MySQL password (leave blank if none)
DB_NAME=school_feedback_nlp

# Authentication
JWT_SECRET=your_super_secret_key_change_this_in_production
JWT_EXPIRE=7d

# Server
PORT=5000
NODE_ENV=development
API_BASE_URL=http://localhost:5000/api

# External Services (AI Module)
AI_SERVICE_URL=http://localhost:5001
AI_SERVICE_TIMEOUT=30000

# CORS (for frontend)
CORS_ORIGIN=http://localhost:3000

# Logging
LOG_LEVEL=debug
```

### 2.5 Test Backend

```bash
# Start development server
npm run dev
```

Expected output:
```
> backend@1.0.0 dev
> nodemon src/app.js

[server] running at http://localhost:5000
Connected to database
```

### 2.6 Verify Backend Health

In another terminal:
```bash
curl http://localhost:5000/health
```

Expected response:
```json
{
  "status": "ok",
  "timestamp": "2026-04-13T..."
}
```

---

## 🤖 Step 3: AI/NLP Module Setup

### 3.1 Navigate to AI Module Directory

```bash
cd ai-model
```

### 3.2 Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal

### 3.3 Upgrade pip (Recommended)

```bash
pip install --upgrade pip
```

### 3.4 Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask, scikit-learn, pandas, numpy, nltk, underthesea, etc.

*Note: This may take 2-5 minutes depending on internet speed*

### 3.5 Create Environment File

```bash
cp .env.example .env
```

### 3.6 Train ML Models

```bash
python train.py
```

**What happens:**
1. Loads 40+ training samples from dataset.py
2. Preprocesses text (cleaning, tokenization)
3. Trains 2 models:
   - Category classification (Logistic Regression)
   - Priority prediction (SVM)
4. Saves models to `/models/` directory

**Expected output:**
```
Loading training data...
Preprocessing texts...
Training TF-IDF vectorizer...
Training category model...
...
Training complete!
Models saved to ./models/
```

### 3.7 Start AI Service

```bash
python app.py
```

Expected output:
```
 * Running on http://localhost:5001
 * Use CTRL+C to quit
```

### 3.8 Verify AI Service

In another terminal:
```bash
curl http://localhost:5001/health
```

Or test with prediction:
```bash
curl -X POST http://localhost:5001/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bàn ghế lớp 10A cũ cần thay mới"}'
```

Expected response:
```json
{
  "category": "Cơ sở vật chất",
  "priority": "low",
  "confidence": 0.87
}
```

---

## 🎨 Step 4: Frontend Setup

### 4.1 Navigate to Frontend Directory

From project root:
```bash
cd frontend
```

### 4.2 Install Node.js Dependencies

```bash
npm install
```

This installs:
- React, React Router, Axios, Chart.js, Tailwind, Vite, etc.

### 4.3 Create Environment File

```bash
cp .env.example .env
```

### 4.4 Edit .env File

```env
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_APP_NAME=School Feedback NLP
```

### 4.5 Start Development Server

```bash
npm run dev
```

Expected output:
```
  VITE v4.4.0  ready in 123 ms

  ➜  Local:   http://localhost:3000/
  ➜  press h to show help
```

---

## ✅ Complete System Check

### Terminal Layout (Recommended)

Open 4 terminals:

**Terminal 1: Database**
```bash
# Leave MySQL running in background
# Or check it's running
mysql -u root -p
```

**Terminal 2: Backend**
```bash
cd backend
npm run dev
# Should show: running at http://localhost:5000
```

**Terminal 3: AI Module**
```bash
cd ai-model
source venv/bin/activate  # or venv\Scripts\activate on Windows
python app.py
# Should show: Running on http://localhost:5001
```

**Terminal 4: Frontend**
```bash
cd frontend
npm run dev
# Should show: Local: http://localhost:3000
```

### Verification Checklist

```
Database:
✅ [ ] MySQL running on port 3306
✅ [ ] Schema and tables created
✅ [ ] Demo data seeded

Backend:
✅ [ ] Server running on http://localhost:5000
✅ [ ] /health endpoint responds
✅ [ ] Connected to database
✅ [ ] Can reach AI service

AI Module:
✅ [ ] Models trained and saved in /models/
✅ [ ] Server running on http://localhost:5001
✅ [ ] /health endpoint responds
✅ [ ] Can make predictions

Frontend:
✅ [ ] Dev server running on http://localhost:3000
✅ [ ] Can load login page
✅ [ ] Can connect to backend API
```

---

## 🔐 Test Authentication

### 1. Open http://localhost:3000 in Browser

### 2. Login with Demo Account

**Student Account:**
- Email: `student1@school.local`
- Password: `password123`

**Manager Account:**
- Email: `admin@school.local`
- Password: `password123`

### 3. Expected Result

✅ Login successful → Redirected to dashboard

---

## 🧪 Test Features

### Student Portal

1. ✅ Submit feedback
   - Title: "Bàn ghế lớp 10A cũ"
   - Content: "Cần thay mới bàn ghế lớp 10A vì quá cũ"
   - Category: (Optional)
   - Click "Send"

2. ✅ View prediction
   - AI should predict category and priority
   - Should show confidence percentage

3. ✅ View feedback history
   - Click "History" tab
   - See all submitted feedbacks

### Manager Dashboard

1. ✅ View statistics
   - See 4 status cards
   - See pie chart (categories)
   - See bar chart (priorities)

2. ✅ Search/Filter
   - Search for keyword
   - Filter by status
   - Filter by priority

3. ✅ Update feedback
   - Click feedback row
   - Modal opens
   - Change status
   - Add notes
   - Click Save

---

## 🐛 Common Issues & Solutions

### Issue 1: "Cannot connect to MySQL"

**Solution:**
```bash
# Check MySQL is running
mysql -u root -p

# If error, restart MySQL
# Windows: Services → MySQL → Restart
# macOS: System Preferences → MySQL → Restart
# Linux: sudo service mysql restart
```

### Issue 2: "Port 5000 already in use"

**Solution:**
```bash
# Option 1: Kill process on port 5000
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5000 | xargs kill -9

# Option 2: Use different port
# Edit backend/.env
PORT=5001
```

### Issue 3: "Models not found" error

**Solution:**
```bash
cd ai-model
python train.py
# Wait for training to complete
# Check /models/ directory created
ls models/  # or dir models\ on Windows
```

### Issue 4: "CORS error" in browser

**Solution:**
```bash
# Ensure backend .env has:
CORS_ORIGIN=http://localhost:3000

# Restart backend server
# Press Ctrl+C in backend terminal
npm run dev
```

### Issue 5: "Cannot find module" error

**Solution:**
```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# For Python
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Issue 6: Frontend shows "Cannot reach API"

**Solution:**
```bash
# Check backend is running
curl http://localhost:5000/health

# Check .env file
cat frontend/.env
# Should have: REACT_APP_API_URL=http://localhost:5000/api

# Verify Vite proxy config
cat frontend/vite.config.js
# Should have: proxy to /api -> http://localhost:5000
```

---

## 📦 Production Deployment

### Build for Production

**Frontend:**
```bash
cd frontend
npm run build
# Creates optimized build in dist/ folder
```

**Backend:**
```bash
cd backend
# Use pm2 or systemd for process management
npm install -g pm2
pm2 start src/app.js --name "school-feedback-api"
```

**AI Module:**
```bash
cd ai-model
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5001 app:app
```

### Environment Variables (Production)

**backend/.env:**
```env
DB_HOST=production_db_host
DB_USER=production_db_user
DB_PASSWORD=strong_password
JWT_SECRET=very_long_random_secret_key
NODE_ENV=production
CORS_ORIGIN=https://yourdomain.com
```

**ai-model/.env:**
```env
FLASK_ENV=production
DEBUG=False
PORT=5001
```

---

## 🚀 Quick Start Script (Linux/macOS)

Create `setup.sh`:

```bash
#!/bin/bash

echo "🔧 Setting up School Feedback NLP System"

# Database
echo "📦 Setting up database..."
mysql -u root -p < database/schema.sql
mysql -u root -p < database/seed.sql

# Backend
echo "🔧 Setting up backend..."
cd backend
cp .env.example .env
npm install
cd ..

# AI Module
echo "🤖 Setting up AI module..."
cd ai-model
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python train.py
cd ..

# Frontend
echo "🎨 Setting up frontend..."
cd frontend
cp .env.example .env
npm install
cd ..

echo "✅ Setup complete!"
echo "📝 Next steps:"
echo "1. Edit backend/.env with your database credentials"
echo "2. Run: cd backend && npm run dev"
echo "3. Run: cd ai-model && python app.py (in new terminal)"
echo "4. Run: cd frontend && npm run dev (in new terminal)"
```

Run it:
```bash
chmod +x setup.sh
./setup.sh
```

---

## 📖 Documentation Links

- [Main README](../README.md)
- [Architecture Docs](docs/architecture.md)
- [API Documentation](docs/api-docs.md)
- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
- [AI Module README](ai-model/README.md)

---

## ✉️ Support

If you encounter issues:

1. Check relevant README.md in each service directory
2. Review troubleshooting section above
3. Check logs in browser console (Frontend)
4. Check terminal output (Backend & AI)
5. Check MySQL Workbench for database issues

---

**Version:** 1.0.0  
**Last Updated:** April 2026
