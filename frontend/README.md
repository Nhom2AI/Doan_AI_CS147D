# 🎨 Frontend Application

React + Vite + TailwindCSS user interface for School Feedback NLP system.

---

## 📋 Quick Start

```bash
# Install dependencies
npm install

# Setup environment
cp .env.example .env

# Start dev server
npm run dev

# Open http://localhost:3000 in browser
```

---

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable components
│   │   └── ProtectedRoute.jsx
│   │
│   ├── pages/               # Page components
│   │   ├── Login.jsx
│   │   ├── StudentPortal.jsx
│   │   └── ManagerDashboard.jsx
│   │
│   ├── context/             # React Context API
│   │   └── AuthContext.jsx
│   │
│   ├── hooks/               # Custom hooks
│   │   └── useAuth.js
│   │
│   ├── utils/               # Utilities
│   │   └── api.js
│   │
│   ├── App.jsx              # Main routing
│   ├── main.jsx             # App entry point
│   └── index.css            # Global styles
│
├── index.html               # HTML template
├── package.json
├── vite.config.js           # Vite configuration
├── tailwind.config.js       # TailwindCSS config
├── postcss.config.js        # PostCSS config
├── .env.example
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Node.js 16+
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

3. **Configure backend URL**
   ```env
   # .env
   REACT_APP_API_URL=http://localhost:5000/api
   REACT_APP_APP_NAME=School Feedback NLP
   ```

---

## ▶️ Running

### Development Server
```bash
npm run dev
```
- Opens http://localhost:3000
- Hot reload on file changes
- Vite proxy forwards `/api/*` to http://localhost:5000

### Production Build
```bash
npm run build
```
Creates optimized build in `dist/` folder

### Preview Build
```bash
npm run preview
```
Serves production build locally for testing

---

## 🎯 Pages

### 1. Login Page (`/login`)

**Features:**
- Email/password form
- Demo credentials display
- Error messages
- Auto-redirect if logged in
- Gradient background

**Use Cases:**
```
User input:
- Email: student1@school.local
- Password: password123
```

---

### 2. Student Portal (`/`)

**Features:**
- Tabbed interface (Create Feedback | History)

#### Create Feedback Tab
```
Form Fields:
- Title (min 3 chars)
- Content (min 10 chars)
- Initial Category (optional dropdown)

Actions:
- Real-time validation
- Submit button
- Success/error messages
- Auto-clear form on success
```

#### History Tab
```
Display:
- List of student's feedbacks
- Card-based layout
- Shows:
  - Title
  - Category badge
  - Priority badge (color-coded)
  - Status badge
  - Confidence percentage
  - Created date
  - Resolution notes (if resolved)

Features:
- Pagination (10 per page)
- Auto-refresh after submit
```

---

### 3. Manager Dashboard (`/`)

**Features:**

#### Statistics Cards
```
Display 4 cards:
- Pending: XX
- In Progress: XX
- Resolved: XX
- Closed: XX
```

#### Charts
```
Pie Chart:
- Feedbacks by category (7 categories)
- Different colors for each

Bar Chart:
- Feedbacks by priority level
- Shows: low, medium, high, critical
```

#### Search & Filter
```
Search:
- Free text search across title/content
- Real-time results

Filters:
- Status dropdown (pending/in_progress/resolved/closed)
- Priority dropdown (low/medium/high/critical)
```

#### Feedback Table
```
Columns:
- Title
- Student Name
- Category
- Priority (badge)
- Status (badge)
- Action (View/Update)

Features:
- Click row for details
- Sortable columns
- Pagination
```

#### Update Modal
```
Shows feedback details:
- Title, Content
- Student info
- Category, Priority, Confidence

Actions:
- Dropdown to change status
- Textarea for resolution notes
- Save/Cancel buttons
```

---

## 🔐 Authentication Flow

```
1. User enters email/password
   ↓
2. POST /api/auth/login
   ↓
3. Backend returns JWT token
   ↓
4. Token stored in localStorage
   ↓
5. AuthContext updated
   ↓
6. User redirected to dashboard
   ↓
7. All requests include Authorization header
   ↓
8. On 401 response → redirect to login
```

---

## 🪝 Custom Hooks

### useAuth()

```javascript
const { 
  user,              // Current user object
  loading,           // Loading state
  isAuthenticated,   // Boolean
  isStudent,         // Boolean
  isManager,         // Boolean
  login,             // Function(email, password)
  logout             // Function()
} = useAuth();
```

---

## 🌐 API Integration

### API Client (utils/api.js)

```javascript
// Auth API
authAPI.login(email, password)
authAPI.getMe()
authAPI.logout()

// Feedback API
feedbackAPI.create(title, content, initial_category)
feedbackAPI.getAll(page, limit, filters)
feedbackAPI.getById(id)
feedbackAPI.updateStatus(id, status, resolution_notes)
feedbackAPI.search(query, page, limit)
feedbackAPI.getStatistics()
```

### Request Interceptor

All requests automatically include:
```javascript
{
  "Authorization": "Bearer <token>"
}
```

### Response Interceptor

Auto-redirect to login on 401 errors

---

## 🎨 Styling

### TailwindCSS

Utility-first CSS framework with:
- Responsive breakpoints
- Color system
- Spacing scales
- Built-in components

### Custom Styles (index.css)

```css
/* Line clamping */
.truncate-2 { /* 2 lines max */ }
.truncate-3 { /* 3 lines max */ }

/* Animations */
@keyframes fadeIn { /* Fade in effect */ }

/* Scrollbar styling */
::-webkit-scrollbar { /* Custom scrollbar */ }
```

---

## 🎯 Component Hierarchy

```
App
├── AuthProvider
│   ├── ProtectedRoute
│   │   ├── StudentPortal (if student)
│   │   └── ManagerDashboard (if manager)
│   └── Login
```

---

## 🔄 State Management

### Authentication State (Context API)

```javascript
{
  user: {
    id, email, full_name, role, student_id, class
  },
  loading: boolean,
  error: string | null,
  isAuthenticated: boolean
}
```

### Component State (useState)

```javascript
// StudentPortal
const [activeTab, setActiveTab]         // "create" | "history"
const [formData, setFormData]           // form fields
const [feedbacks, setFeedbacks]         // feedback list
const [isLoading, setIsLoading]         // loading state

// ManagerDashboard
const [feedbacks, setFeedbacks]         // all feedbacks
const [filters, setFilters]             // search/filter state
const [selectedFeedback, setSelectedFeedback] // modal
const [stats, setStats]                 // statistics
```

---

## 📊 Chart Integration

### Using Chart.js + react-chartjs-2

```javascript
import { Chart as ChartJS, ... } from 'chart.js'
import { Pie, Bar } from 'react-chartjs-2'

// Pie Chart (Categories)
<Pie data={pieChartData} options={pieOptions} />

// Bar Chart (Priorities)
<Bar data={barChartData} options={barOptions} />
```

---

## 📱 Responsive Design

### Breakpoints

```css
sm: 640px   /* Tablets */
md: 768px   /* Small laptops */
lg: 1024px  /* Laptops */
xl: 1280px  /* Desktops */
2xl: 1536px /* Large screens */
```

### Examples

```html
<!-- Stack on mobile, grid on desktop -->
<div class="flex flex-col md:flex-row gap-4">
  <div class="w-full md:w-1/2">...</div>
  <div class="w-full md:w-1/2">...</div>
</div>
```

---

## 🌈 Color System

### Primary Colors
- Primary: Blue (#3B82F6)
- Secondary: Purple (#8B5CF6)
- Accent: Indigo (#6366F1)

### Status Colors
```css
Pending: Amber (#F59E0B)
In Progress: Blue (#3B82F6)
Resolved: Green (#10B981)
Closed: Gray (#6B7280)
```

### Priority Colors
```css
Low: Green (#10B981)
Medium: Yellow (#F59E0B)
High: Orange (#F97316)
Critical: Red (#EF4444)
```

---

## 🧪 Testing Requirements

Before submitting feedback form:
- ✅ Title at least 3 characters
- ✅ Content at least 10 characters
- ✅ Form shows errors inline
- ✅ Submit button disabled while saving

---

## 🐛 Common Issues

### Issue: Blank page on load
```
Solution: Check REACT_APP_API_URL in .env
- Should match backend URL
- Default: http://localhost:5000/api
```

### Issue: Login fails
```
Solution:
1. Verify backend is running (http://localhost:5000/health)
2. Check credentials in seed.sql
3. Check browser console for error
```

### Issue: CORS error
```
Solution:
1. Backend CORS_ORIGIN should include frontend URL
2. Check .env in backend: CORS_ORIGIN=http://localhost:3000
3. Restart backend server
```

### Issue: Charts not displaying
```
Solution:
1. Ensure Chart.js and react-chartjs-2 installed
2. Check chart data format
3. Verify statistics API returns data
```

---

## 🚀 Deployment

### Build

```bash
npm run build
```

Creates optimized bundle in `dist/` folder

### Serve

```bash
# Using Vite preview
npm run preview

# Using simple HTTP server
npm install -g http-server
http-server dist
```

### Deploy to Netlify

```bash
npm install -g netlify-cli
netlify deploy --prod --dir=dist
```

---

## 📚 Dependencies

### Main Dependencies
- `react` 18.2 - UI library
- `react-dom` 18.2 - DOM rendering
- `react-router-dom` v6 - Client routing
- `axios` - HTTP client
- `chart.js` - Chart library
- `react-chartjs-2` - React charts

### Dev Dependencies
- `vite` - Build tool
- `@vitejs/plugin-react` - Vite React plugin
- `tailwindcss` 3.3 - CSS framework
- `postcss` - CSS processor
- `autoprefixer` - CSS vendor prefixes

---

## 🔧 Configuration Files

### vite.config.js
```javascript
// Dev server on port 3000
// Proxy /api requests to http://localhost:5000
// React plugin for JSX support
```

### tailwind.config.js
```javascript
// Scan src/ for JSX/HTML
// Custom theme colors
// Plugin extensions
```

### postcss.config.js
```javascript
// Process Tailwind CSS directives
// Add vendor prefixes
```

---

## 📖 Available Scripts

```bash
npm run dev      # Start dev server (http://localhost:3000)
npm run build    # Build for production
npm run preview  # Preview production build
npm run lint     # Run ESLint (if configured)
npm run format   # Format code (if configured)
```

---

## 🎯 User Flows

### Student Flow
1. Login with student credentials
2. View StudentPortal
3. Create feedback → AI predicts category/priority
4. View history of submissions
5. See status updates
6. Logout

### Manager Flow
1. Login with manager credentials
2. View ManagerDashboard
3. See statistics and charts
4. Search/filter feedbacks
5. Click feedback to view details
6. Update status and add notes
7. Save changes
8. View updated feedback list
9. Logout

---

## 🔒 Security

- ✅ JWT tokens stored in localStorage
- ✅ Automatic token refresh on 401
- ✅ Protected routes check authentication
- ✅ Role-based page access
- ✅ No sensitive data in localStorage (except token)

---

## 📈 Performance Tips

1. **Lazy Load Routes**
   ```javascript
   const StudentPortal = lazy(() => import('./pages/StudentPortal'))
   ```

2. **Memoize Components**
   ```javascript
   export default memo(FeedbackCard)
   ```

3. **Pagination**
   - Default limit: 10 per page
   - Load more on scroll or click

4. **Cache Data**
   - Cache categories in localStorage
   - Cache user profile

---

## 🌍 Internationalization (i18n)

**Future enhancement:** Add support for multiple languages
- Vietnamese (vi)
- English (en)
- Chinese (zh)

---

**Version:** 1.0.0  
**Last Updated:** April 2026
