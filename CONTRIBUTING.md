# 🤝 Contributing Guidelines

Thank you for considering contributing to the School Feedback NLP System! This document provides guidelines for contributing to the project.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Submitting Changes](#submitting-changes)
- [Code Style Guide](#code-style-guide)
- [Testing](#testing)
- [Reporting Bugs](#reporting-bugs)
- [Requesting Features](#requesting-features)

---

## 📜 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please read and adhere to our Code of Conduct:

- ✅ Use welcoming and inclusive language
- ✅ Be respectful of different viewpoints and experiences
- ✅ Gracefully accept constructive criticism
- ✅ Focus on what is best for the community
- ✅ Show empathy towards other community members

### Enforcement

Instances of abusive, harassing, or otherwise unacceptable behavior may be reported by contacting the project maintainers.

---

## 🚀 Getting Started

### Prerequisites

- Node.js 16+
- Python 3.8+
- MySQL 8.0+
- Git

### Fork and Clone

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/school-feedback-nlp.git
cd school-feedback-nlp

# Add upstream remote
git remote add upstream https://github.com/ORIGINAL_OWNER/school-feedback-nlp.git
```

---

## 💻 Development Setup

### Backend Development

```bash
cd backend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with your MySQL credentials
nano .env

# Start development server
npm run dev
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start development server
npm run dev

# Open http://localhost:3000
```

### AI Module Development

```bash
cd ai-model

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Train models
python train.py

# Start Flask server
python app.py
```

---

## ✏️ Making Changes

### Branch Naming Convention

```
git checkout -b feature/your-feature-name
git checkout -b fix/bug-description
git checkout -b docs/documentation-update
git checkout -b refactor/component-name
```

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat` - New feature
- `fix` - Bug fix
- `docs` - Documentation
- `style` - Code style changes
- `refactor` - Code refactoring
- `test` - Adding tests
- `perf` - Performance improvements
- `chore` - Build, dependencies, etc.

**Examples:**

```
feat(feedback): add search functionality
fix(auth): resolve JWT token expiration issue
docs(api): update API documentation
style(frontend): format React components
refactor(backend): simplify database queries
test(models): add unit tests for prediction
```

---

## 🔄 Submitting Changes

### Before Submitting

1. **Sync with upstream**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Test your changes**
   ```bash
   # Backend
   cd backend && npm test
   
   # Frontend
   cd frontend && npm test
   
   # AI Module
   cd ai-model && pytest tests/
   ```

3. **Check code quality**
   ```bash
   # ESLint
   npm run lint
   
   # Format code
   npm run format
   ```

### Push Changes

```bash
# Push to your fork
git push origin feature/your-feature-name
```

### Create Pull Request

1. Go to GitHub
2. Click "New Pull Request"
3. Select your branch
4. Fill in PR template:
   ```markdown
   ## Description
   What does this PR do?
   
   ## Related Issues
   Fixes #123
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Breaking change
   
   ## How to Test
   Steps to test the changes
   
   ## Screenshots (if applicable)
   ```

---

## 📝 Code Style Guide

### JavaScript/React

**ESLint Configuration:**
```json
{
  "extends": "airbnb",
  "rules": {
    "react/prop-types": "warn",
    "no-console": "warn"
  }
}
```

**Naming Conventions:**
```javascript
// Components: PascalCase
const FeedbackCard = () => { }

// Functions: camelCase
const getUserFeedback = () => { }

// Constants: UPPER_SNAKE_CASE
const MAX_FEEDBACK_LENGTH = 500

// Private variables: _camelCase
const _internalHelper = () => { }
```

**Always use:**
```javascript
// ✅ Arrow functions
const handleClick = () => { }

// ✅ Destructuring
const { user, role } = authContext

// ✅ Template literals
const message = `Hello, ${name}`

// ✅ Const/let (not var)
const myVar = 'value'

// ✅ Optional chaining
const email = user?.email

// ✅ Nullish coalescing
const value = data ?? defaultValue
```

### Python

**Style Guide: PEP 8**

```python
# ✅ Function names: snake_case
def get_user_feedbacks():
    pass

# ✅ Class names: PascalCase
class FeedbackPredictor:
    pass

# ✅ Constants: UPPER_SNAKE_CASE
MAX_FEATURES = 500

# ✅ Type hints
def predict(text: str) -> dict:
    pass

# ✅ Docstrings
def train_model():
    """Train ML models on dataset."""
    pass
```

---

## 🧪 Testing

### Backend Tests

```bash
cd backend
npm test
```

**Test structure:**
```javascript
// tests/auth.test.js
describe('Auth Controller', () => {
  it('should login with valid credentials', () => {
    // test code
  })
})
```

### Frontend Tests

```bash
cd frontend
npm test
```

**Test structure:**
```javascript
// src/__tests__/components/Login.test.jsx
describe('Login Component', () => {
  it('should render login form', () => {
    // test code
  })
})
```

### AI Module Tests

```bash
cd ai-model
pytest tests/
```

**Test structure:**
```python
# tests/test_predict.py
def test_predict_category():
    """Test category prediction."""
    predictor = get_predictor()
    result = predictor.predict("Bàn ghế cũ")
    assert result['category'] == 'Cơ sở vật chất'
```

---

## 🐛 Reporting Bugs

### Bug Report Template

**Title:** Brief description of the bug

**Description:**
```
## Bug Description
Clear and concise description of the bug.

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen?

## Actual Behavior
What actually happens?

## Environment
- OS: [e.g., Windows 10, macOS]
- Browser: [e.g., Chrome 90]
- Node version: [e.g., 16.0.0]
- Python version: [e.g., 3.9.5]

## Screenshots
If applicable, add screenshots

## Additional Context
Any other context about the problem
```

---

## ✨ Requesting Features

### Feature Request Template

**Title:** Brief description of the feature

**Description:**
```
## Feature Description
Clear description of what feature you'd like

## Problem it solves
What problem does this solve?

## Proposed Solution
How should this be implemented?

## Alternative Solutions
Any alternative approaches?

## Additional Context
Any other context or mockups
```

---

## 📚 Documentation

### Adding Documentation

1. **API Documentation**
   - Update `docs/api-docs.md`
   - Document endpoint purpose, parameters, responses

2. **Architecture Documentation**
   - Update `docs/architecture.md` if changing structure
   - Add diagrams if relevant

3. **README Updates**
   - Update relevant service-specific README
   - Keep main README.md in sync

4. **Setup Guide**
   - Update `docs/SETUP_GUIDE.md` if adding new setup steps

### Documentation Format

```markdown
# Title

## Description
What is this about?

## Usage
How to use it?

## Example
Code example

## Related Links
- Link 1
- Link 2
```

---

## 🎯 Development Workflow

### Step-by-step Example

1. **Create branch**
   ```bash
   git checkout -b feature/add-export-button
   ```

2. **Make changes**
   ```bash
   # Edit files
   # Test your changes
   ```

3. **Commit changes**
   ```bash
   git add .
   git commit -m "feat(dashboard): add export to CSV button"
   ```

4. **Push to fork**
   ```bash
   git push origin feature/add-export-button
   ```

5. **Create PR on GitHub**
   - Click "New Pull Request"
   - Describe what you changed and why

6. **Address review comments**
   ```bash
   # Make requested changes
   git commit -m "refactor: address PR review comments"
   git push origin feature/add-export-button
   ```

7. **Merge**
   - Maintainer merges your PR
   - Celebrate! 🎉

---

## 🔍 Code Review Checklist

Before submitting, verify:

**Frontend:**
- [ ] Code follows React best practices
- [ ] Components are reusable
- [ ] Props are validated
- [ ] Error handling is present
- [ ] Responsive design tested
- [ ] Accessibility considered

**Backend:**
- [ ] Endpoints are properly protected
- [ ] Input validation is done
- [ ] Error responses are meaningful
- [ ] Database queries are optimized
- [ ] CORS is configured correctly

**AI Module:**
- [ ] Code follows PEP 8
- [ ] Functions have docstrings
- [ ] Type hints are used
- [ ] Edge cases handled
- [ ] Performance acceptable

---

## 🚀 Deployment Considerations

- Avoid breaking changes in APIs
- Maintain backward compatibility
- Document migrations if needed
- Test on multiple environments
- Add deprecation warnings before removing features

---

## 📮 Communication

- **Issues:** For bugs and feature requests
- **Discussions:** For questions and ideas
- **Pull Requests:** For code contributions
- **Email:** For security issues (don't open public issues)

---

## 📖 Additional Resources

- [React Documentation](https://react.dev/)
- [Express.js Guide](https://expressjs.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Git Workflow](https://git-scm.com/book/en/v2)
- [PEP 8 Style Guide](https://pep8.org/)

---

## ❓ Questions?

Feel free to:
- Open a discussion
- Comment on relevant issues
- Ask in the community forum

---

**Thank you for contributing! Your efforts help make this project better for everyone! 🙏**

---

**Last Updated:** April 2026
