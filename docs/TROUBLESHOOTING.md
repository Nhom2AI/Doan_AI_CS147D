# 🔧 Troubleshooting Guide

**Solutions for common issues encountered during development and deployment**

---

## 📋 Table of Contents

- [Installation Issues](#installation-issues)
- [Database Issues](#database-issues)
- [Backend Issues](#backend-issues)
- [Frontend Issues](#frontend-issues)
- [AI/NLP Module Issues](#ainlp-module-issues)
- [Integration Issues](#integration-issues)
- [Performance Issues](#performance-issues)
- [Deployment Issues](#deployment-issues)

---

## 📦 Installation Issues

### Issue: "npm ERR! code ENOENT"

**Problem:** npm cannot find a package

**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

---

### Issue: "python: command not found"

**Problem:** Python not installed or not in PATH

**Solution:**

**Windows:**
1. Download Python from https://www.python.org/
2. During installation, check "Add Python to PATH"
3. Restart terminal
4. Verify: `python --version`

**macOS:**
```bash
# Install with Homebrew
brew install python3

# Create symlink
ln -s /usr/local/bin/python3 /usr/local/bin/python
```

**Linux:**
```bash
sudo apt-get install python3 python3-pip
```

---

### Issue: "node_modules permission denied"

**Problem:** Permission issues with node_modules directory

**Solution:**

**Windows:**
```bash
# Run as Administrator
# Or use npm fix permissions
npm install --save-dev --legacy-peer-deps
```

**macOS/Linux:**
```bash
# Fix permissions
sudo chown -R $USER:$USER node_modules/

# Or reinstall
rm -rf node_modules
npm install
```

---

### Issue: "Module not found: 'X'"

**Problem:** A required module wasn't installed

**Solution:**
```bash
# Install specific package
npm install <package-name>

# For Python
pip install <package-name>

# Reinstall all dependencies
npm install
pip install -r requirements.txt
```

---

## 🗄️ Database Issues

### Issue: "Access denied for user 'root'@'localhost'"

**Problem:** Wrong MySQL credentials

**Solution:**
1. Verify MySQL is running
2. Check `.env` file has correct credentials
3. Test connection manually:
   ```bash
   mysql -h localhost -u root -p
   ```
4. If forgot password:
   - Windows: Use MySQL Workbench
   - macOS/Linux: Use `mysqladmin`

---

### Issue: "Can't connect to MySQL server on 'localhost:3306'"

**Problem:** MySQL service not running

**Solution:**

**Windows:**
```bash
# Start MySQL service
net start MySQL80

# If not working, restart:
net stop MySQL80
net start MySQL80
```

**macOS:**
```bash
# Using Homebrew
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
```

---

### Issue: "Table 'school_feedback_nlp' doesn't exist"

**Problem:** Database not created or not selected

**Solution:**
```bash
# Recreate database and schema
mysql -u root -p < database/schema.sql
mysql -u root -p < database/seed.sql

# Verify
mysql -u root -p
USE school_feedback_nlp;
SHOW TABLES;
```

---

### Issue: "Port 3306 already in use"

**Problem:** Another MySQL instance running

**Solution:**

**Windows:**
```bash
netstat -ano | findstr :3306
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -ti:3306 | xargs kill -9
```

---

### Issue: "SQLError: connect ECONNREFUSED 127.0.0.1:3306"

**Problem:** Backend can't connect to MySQL

**Solution:**
1. Check MySQL is running
2. Verify credentials in `.env`:
   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD= # (if empty, leave blank)
   DB_NAME=school_feedback_nlp
   ```
3. Test connection:
   ```bash
   mysql -u root -p -h localhost
   ```

---

### Issue: "Disk full when importing schema.sql"

**Problem:** Not enough disk space

**Solution:**
```bash
# Check disk space
df -h  # macOS/Linux
dir   # Windows

# Clean up space or use a different drive
```

---

## 🔧 Backend Issues

### Issue: "Port 5000 already in use"

**Problem:** Another service using port 5000

**Solution:**

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Or use different port
# Edit backend/.env
PORT=5001
```

**macOS/Linux:**
```bash
lsof -ti:5000 | xargs kill -9

# Or use different port
export PORT=5001
npm run dev
```

---

### Issue: "Cannot find module 'express'"

**Problem:** Dependencies not installed

**Solution:**
```bash
cd backend
npm install
npm start
```

---

### Issue: "JWT_SECRET is not defined"

**Problem:** Missing environment variable

**Solution:**
1. Check `.env` file exists
2. Verify it has `JWT_SECRET` set:
   ```env
   JWT_SECRET=your_secret_key_here
   ```
3. Restart server:
   ```bash
   npm run dev
   ```

---

### Issue: "CORS error: No 'Access-Control-Allow-Origin' header"

**Problem:** CORS not properly configured

**Solution:**
1. Check backend `.env`:
   ```env
   CORS_ORIGIN=http://localhost:3000
   ```
2. Verify frontend URL matches your setup
3. Restart backend:
   ```bash
   npm run dev
   ```

---

### Issue: "Login endpoint returns 500 error"

**Problem:** Database or AI service error

**Solution:**
1. Check database connection:
   ```bash
   curl http://localhost:5000/health/db
   ```
2. Check AI service connection:
   ```bash
   curl http://localhost:5000/health/ai
   ```
3. Check backend logs for errors
4. Verify MySQL is running

---

### Issue: "Cannot read property 'id' of null"

**Problem:** User not found in database

**Solution:**
1. Verify seed data:
   ```bash
   mysql -u root -p
   USE school_feedback_nlp;
   SELECT * FROM users;
   ```
2. Reseed database:
   ```bash
   mysql -u root -p < database/seed.sql
   ```
3. Check email/password match

---

### Issue: "Feedback creation fails silently"

**Problem:** AI service unreachable

**Solution:**
1. Check AI service is running on port 5001
2. Check `AI_SERVICE_URL` in backend `.env`:
   ```env
   AI_SERVICE_URL=http://localhost:5001
   ```
3. Test AI service:
   ```bash
   curl http://localhost:5001/health
   ```

---

## 🎨 Frontend Issues

### Issue: "Port 3000 already in use"

**Problem:** Another service using port 3000

**Solution:**
```bash
# Kill process
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:3000 | xargs kill -9

# Or use different port
npm run dev -- --port 3001
```

---

### Issue: "Blank white page on load"

**Problem:** React app not rendering

**Solution:**
1. Check browser console for errors (F12)
2. Verify `vite.config.js` is correct
3. Clear browser cache:
   ```bash
   # Press Ctrl+Shift+Delete
   # Clear cache and cookies
   ```
4. Restart dev server:
   ```bash
   npm run dev
   ```

---

### Issue: "Cannot reach API" warning

**Problem:** Frontend can't connect to backend

**Solution:**
1. Check backend is running:
   ```bash
   curl http://localhost:5000/health
   ```
2. Verify `.env` is correct:
   ```env
   REACT_APP_API_URL=http://localhost:5000/api
   ```
3. Check CORS on backend
4. Check browser network tab (F12)

---

### Issue: "Login page shows but can't submit"

**Problem:** Form validation or API error

**Solution:**
1. Check browser console (F12) for errors
2. Verify email format
3. Check demo accounts exist in database
4. Verify backend API is responding:
   ```bash
   curl -X POST http://localhost:5000/api/auth/login \
     -H "Content-Type: application/json" \
     -d '{"email":"student1@school.local","password":"password123"}'
   ```

---

### Issue: "Charts not displaying"

**Problem:** Chart.js or data issue

**Solution:**
1. Check if stats API returns data:
   ```bash
   curl "http://localhost:5000/api/feedbacks/stats/overview" \
     -H "Authorization: Bearer <TOKEN>"
   ```
2. Verify Chart.js is installed:
   ```bash
   npm list chart.js react-chartjs-2
   ```
3. Check browser console for errors
4. Verify data structure matches chart config

---

### Issue: "Module not found for Tailwind CSS"

**Problem:** TailwindCSS not properly configured

**Solution:**
```bash
# Reinstall dependencies
npm install

# Verify config files
ls -la | grep tailwind

# Clear Vite cache
rm -rf node_modules/.vite

# Restart
npm run dev
```

---

### Issue: "localStorage errors"

**Problem:** Browser storage issues

**Solution:**
1. Clear localStorage:
   - Press F12 → Application → Local Storage → Clear All
2. Check browser settings allow storage
3. Try incognito/private mode
4. Check localStorage size (usually 5-10MB limit)

---

## 🤖 AI/NLP Module Issues

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Problem:** scikit-learn not installed

**Solution:**
```bash
cd ai-model
pip install scikit-learn
# or reinstall all
pip install -r requirements.txt
```

---

### Issue: "Models not found" when starting Flask

**Problem:** Models not trained yet

**Solution:**
```bash
cd ai-model
python train.py

# Verify models created
ls -la models/
```

---

### Issue: "No module named 'underthesea'"

**Problem:** Vietnamese NLP library not installed

**Solution:**
```bash
pip install underthesea

# Or if network issues
pip install --no-cache-dir underthesea
```

---

### Issue: "NLTK data not found"

**Problem:** NLTK datasets missing

**Solution:**
```python
python
>>> import nltk
>>> nltk.download('punkt')
>>> nltk.download('stopwords')
>>> exit()
```

---

### Issue: "Port 5001 already in use"

**Problem:** Another process using port 5001

**Solution:**
```bash
# Windows
netstat -ano | findstr :5001
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5001 | xargs kill -9

# Or edit ai-model/.env
PORT=5002
```

---

### Issue: "Prediction takes very long time"

**Problem:** Models loading slowly

**Solution:**
1. Model loading is one-time only (cached after)
2. First prediction is slower
3. Check CPU usage
4. Ensure models are fully trained

---

### Issue: "Pickle error when loading models"

**Problem:** Models saved with different Python version

**Solution:**
```bash
# Retrain models
cd ai-model
rm -rf models/
python train.py
```

---

### Issue: "Prediction accuracy is low"

**Problem:** Poor model quality

**Solution:**
1. Add more training data to `dataset/dataset.py`
2. Adjust preprocessing in `preprocessing/cleaner.py`
3. Try different models
4. Tune hyperparameters in `train.py`
5. Ensure training data is balanced

---

## 🔌 Integration Issues

### Issue: "Backend can't reach AI service"

**Problem:** Network connectivity issue

**Solution:**
1. Ensure AI service is running on port 5001
2. Check `AI_SERVICE_URL` in backend `.env`
3. Test directly:
   ```bash
   curl http://localhost:5001/health
   ```
4. Check firewall settings
5. Try `127.0.0.1` instead of `localhost`

---

### Issue: "Frontend receives wrong data"

**Problem:** Backend response format issue

**Solution:**
1. Check API response format:
   ```bash
   curl http://localhost:5000/api/feedbacks \
     -H "Authorization: Bearer <TOKEN>"
   ```
2. Verify response has expected fields
3. Check browser network tab (F12)
4. Verify pagination works

---

### Issue: "Token expires prematurely"

**Problem:** JWT expiration too short

**Solution:**
1. Edit backend `.env`:
   ```env
   JWT_EXPIRE=7d  # Increase from default if needed
   ```
2. Restart backend
3. Frontend will need to handle token refresh

---

### Issue: "Authorization header missing"

**Problem:** Axios interceptor not working

**Solution:**
1. Check `frontend/src/utils/api.js`:
   ```javascript
   // Verify Authorization header is set
   api.interceptors.request.use((config) => {
     const token = localStorage.getItem('token')
     if (token) {
       config.headers.Authorization = \`Bearer \${token}\`
     }
     return config
   })
   ```
2. Verify token is stored in localStorage
3. Check browser console

---

## ⚡ Performance Issues

### Issue: "Page loads slowly"

**Problem:** Network or API latency

**Solution:**
1. Check backend response time:
   ```bash
   time curl http://localhost:5000/health
   ```
2. Check database query performance
3. Add pagination to large lists
4. Implement caching

---

### Issue: "Dashboard charts render slowly"

**Problem:** Large dataset or inefficient rendering

**Solution:**
1. Limit data points for charts
2. Use pagination for table
3. Cache statistics data
4. Check browser performance (F12 → Performance)

---

### Issue: "Memory leak in frontend"

**Problem:** Components not cleaning up properly

**Solution:**
1. Check React useEffect cleanup:
   ```javascript
   useEffect(() => {
     // Cleanup
     return () => {
       // Cancel subscriptions, timers, etc.
     }
   }, [])
   ```
2. Check for event listener leaks
3. Profile with React DevTools

---

### Issue: "AI predictions slow down API"

**Problem:** Model inference overhead

**Solution:**
1. Use batch predictions when possible
2. Cache frequently predicted texts
3. Consider model optimization
4. Run AI on separate server

---

## 🚀 Deployment Issues

### Issue: "Environment variables not loaded"

**Problem:** .env file not found or not read

**Solution:**
1. Verify `.env` file exists in correct directory
2. Copy from `.env.example` if missing
3. Verify correct path referenced
4. Restart application

---

### Issue: "Cannot connect to production database"

**Problem:** Database credentials or network issue

**Solution:**
1. Verify production database is running
2. Check firewall allows connections
3. Verify credentials in `.env`:
   ```env
   DB_HOST=production_host
   DB_USER=production_user
   DB_PASSWORD=prod_password
   ```
4. Test connection from server:
   ```bash
   mysql -h prod_host -u prod_user -p
   ```

---

### Issue: "SSL certificate issues"

**Problem:** HTTPS/TLS configuration

**Solution:**
1. Obtain valid SSL certificate
2. Configure web server (Nginx/Apache)
3. Update API URLs to use `https://`
4. Verify certificate validity

---

### Issue: "Application crashes after deployment"

**Problem:** Environment differences

**Solution:**
1. Check server logs
2. Verify all dependencies installed
3. Check environment variables set
4. Verify database connections
5. Test API endpoints

---

## 📞 Getting Help

If issue persists:

1. **Check logs:**
   - Frontend: Browser console (F12)
   - Backend: Terminal output
   - AI: Terminal output
   - Database: MySQL logs

2. **Search existing issues:**
   - GitHub Issues page

3. **Create detailed bug report:**
   - What you were doing
   - What happened
   - What should happen
   - Error messages
   - Environment info

4. **Ask the community:**
   - GitHub Discussions
   - Stack Overflow

---

## 🔍 Debugging Tips

### Backend Debugging

```javascript
// Add console.log
console.log('Received feedback:', req.body)

// Check database
console.log('Query result:', result)

// Error logging
console.error('Error details:', error)

// Use debugger
node --inspect src/app.js
# Open chrome://inspect
```

### Frontend Debugging

```javascript
// Browser console
console.log('State:', state)
console.error('Error:', error)

// React DevTools (F12 → Components)
// Redux DevTools if using Redux

// Network tab
// Check all API calls and responses
```

### Python Debugging

```python
# Print debugging
print(f"Text: {text}")
print(f"Result: {result}")

# Use pdb
import pdb; pdb.set_trace()

# Logging
import logging
logging.debug("Debug message")
```

---

**Version:** 1.0.0  
**Last Updated:** April 2026
