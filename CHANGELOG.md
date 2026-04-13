# 📝 Changelog

All notable changes to the School Feedback NLP System will be documented in this file.

---

## [1.0.0] - 2026-04-13

### ✨ Features

#### Database
- ✅ MySQL schema with 7 tables (users, feedbacks, categories, etc.)
- ✅ Seed data with 40+ realistic feedback samples
- ✅ Proper relationships and foreign keys
- ✅ Indexes for performance

#### Backend API
- ✅ JWT-based authentication (7-day expiry)
- ✅ Role-based access control (student/manager)
- ✅ Feedback CRUD operations
- ✅ Real-time AI prediction integration
- ✅ Search functionality
- ✅ Statistics aggregation
- ✅ Input validation with Joi
- ✅ CORS support for frontend
- ✅ Health check endpoints

#### AI/NLP Module
- ✅ Vietnamese text preprocessing pipeline
  - Emoji removal
  - Special character handling
  - Whitespace normalization
  - Tokenization with underthesea
- ✅ TF-IDF vectorization
- ✅ Multi-class classification (7 categories)
- ✅ Priority prediction (4 levels)
- ✅ Logistic Regression for categories
- ✅ SVM for priority levels
- ✅ Confidence scoring
- ✅ Flask REST API
- ✅ Batch prediction support

#### Frontend Application
- ✅ React 18 with Vite bundler
- ✅ Authentication with JWT tokens
- ✅ Protected routes with role-based access
- ✅ Student Portal
  - Feedback submission form
  - Real-time validation
  - Feedback history with pagination
  - Status tracking
  - Resolution notes display
- ✅ Manager Dashboard
  - Statistics cards
  - Pie chart (feedback by category)
  - Bar chart (feedback by priority)
  - Search and filter
  - Feedback table with sorting
  - Update modal for status changes
- ✅ TailwindCSS responsive design
- ✅ Chart.js integration
- ✅ Axios HTTP client with interceptors
- ✅ Auto-redirect on 401

#### Documentation
- ✅ Setup & Deployment Guide
- ✅ API Documentation
- ✅ Architecture Documentation
- ✅ Service-specific READMEs
- ✅ Contributing Guidelines
- ✅ Troubleshooting Guide
- ✅ Changelog

#### DevOps
- ✅ Environment configuration with .env files
- ✅ .gitignore for all services
- ✅ MIT License
- ✅ Dependency management (package.json, requirements.txt)

### 🎯 Initial Setup

**Prerequisites:**
- Node.js 16+
- Python 3.8+
- MySQL 8.0+

**Quick Start:**
1. Database: `mysql -u root -p < database/schema.sql`
2. Backend: `cd backend && npm install && npm run dev`
3. AI Module: `cd ai-model && pip install -r requirements.txt && python train.py && python app.py`
4. Frontend: `cd frontend && npm install && npm run dev`

### 📊 Demo Credentials

**Student:**
- Email: `student1@school.local`
- Password: `password123`

**Manager:**
- Email: `admin@school.local`
- Password: `password123`

### 🔬 Testing

- Backend API endpoints verified
- AI model predictions tested with Vietnamese samples
- Frontend authentication flow validated
- Database relationships confirmed

---

## 🎯 Planned Features (Roadmap)

### v1.1.0 - Enhanced Search

- [ ] Full-text search with relevance scoring
- [ ] Advanced filters (date range, multiple statuses)
- [ ] Saved filters/searches
- [ ] Search history

### v1.2.0 - Notifications

- [ ] Email notifications for status updates
- [ ] SMS alerts for critical feedbacks
- [ ] Browser push notifications
- [ ] Notification preferences

### v1.3.0 - Analytics

- [ ] Trend analysis dashboard
- [ ] Monthly/weekly reports
- [ ] Export to Excel/PDF
- [ ] Performance metrics

### v1.4.0 - Multi-language Support

- [ ] English translation
- [ ] Chinese (Traditional/Simplified)
- [ ] French translation
- [ ] Language toggle in UI

### v1.5.0 - Advanced ML

- [ ] Ensemble models for better accuracy
- [ ] Active learning for continuous improvement
- [ ] Model performance dashboard
- [ ] Custom model training UI

### v2.0.0 - Mobile & APIs

- [ ] React Native mobile app
- [ ] Public API with rate limiting
- [ ] Webhook support
- [ ] GraphQL API option

---

## 🔧 Technical Details

### Architecture Decisions

1. **Frontend: React + Vite**
   - Fast development server
   - Optimized production builds
   - Modern build tooling

2. **Backend: Express.js**
   - Lightweight and fast
   - Rich ecosystem
   - Easy to deploy

3. **AI/NLP: Python**
   - scikit-learn for models
   - Flask for REST API
   - Easy to extend with new models

4. **Database: MySQL**
   - Reliable and proven
   - Good for structured data
   - Easy to scale

### Choice of Algorithms

- **TF-IDF:** Simple, effective for text classification
- **Logistic Regression:** Interpretable, good baseline
- **SVM:** Better for non-linear patterns
- **Vietnamese Tokenization:** underthesea library handles specific linguistic patterns

### Security Measures

- JWT tokens for stateless authentication
- Password hashing with SHA256
- CORS protection
- Input validation with Joi
- Parameterized SQL queries
- Error messages without sensitive data

---

## 🐛 Known Issues

None currently. Please report issues on GitHub Issues page.

---

## 📈 Performance Metrics

**Target Metrics:**
- AI Prediction latency: < 500ms
- Backend API response: < 200ms
- Frontend page load: < 2s
- Model training time: < 5 minutes

---

## 🔒 Security Considerations

- SSH keys for production deployments
- Environment variables for sensitive data
- HTTPS in production
- Database user with limited permissions
- Regular dependency updates
- Security headers configuration

---

## 📚 Resources Used

### Frontend
- [React 18](https://react.dev/)
- [Vite](https://vitejs.dev/)
- [TailwindCSS](https://tailwindcss.com/)
- [Chart.js](https://www.chartjs.org/)
- [Axios](https://axios-http.com/)

### Backend
- [Express.js](https://expressjs.com/)
- [MySQL2](https://github.com/sidorares/node-mysql2)
- [JWT](https://jwt.io/)
- [Joi](https://joi.dev/)

### AI/NLP
- [scikit-learn](https://scikit-learn.org/)
- [Flask](https://flask.palletsprojects.com/)
- [NLTK](https://www.nltk.org/)
- [underthesea](https://github.com/undertheseanlp/underthesea)

### Database
- [MySQL 8](https://dev.mysql.com/doc/refman/8.0/en/)

---

## 🤝 Contributors

- Frontend Team
- Backend Team
- AI/NLP Team
- Database architect
- Documentation team

---

## 📝 Version History

| Version | Date | Notes |
|---------|------|-------|
| 1.0.0 | 2026-04-13 | Initial release |

---

## 🎉 Acknowledgments

Thank you to all contributors and the open-source community for the amazing libraries and tools used in this project.

---

## 📞 Contact

For questions or support, please:
- Open an issue on GitHub
- Check the documentation
- Review troubleshooting guide
- Visit Discussions page

---

**Current Version:** 1.0.0  
**Status:** ✅ Stable  
**Last Updated:** April 13, 2026
