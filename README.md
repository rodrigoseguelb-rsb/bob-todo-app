# 📝 Todo Application - Flask Backend + JavaScript Frontend

A modern, full-stack todo application built with Flask (Python) backend and vanilla JavaScript frontend. Features a clean, responsive UI and comprehensive REST API with 97.94% test coverage.

![Todo App](https://img.shields.io/badge/Flask-3.0.0-blue)
![Test Coverage](https://img.shields.io/badge/coverage-97.94%25-brightgreen)
![Tests](https://img.shields.io/badge/tests-32%2F32-success)

## ✨ Features

### Backend
- ✅ RESTful API with Flask
- ✅ SQLite database with SQLAlchemy ORM
- ✅ CORS enabled for frontend integration
- ✅ Comprehensive error handling
- ✅ Input validation
- ✅ 97.94% test coverage (32 tests)
- ✅ Pytest with coverage reporting

### Frontend
- ✅ Modern, responsive design
- ✅ Clean and intuitive UI
- ✅ Real-time statistics
- ✅ Filter todos (All/Active/Completed)
- ✅ Toast notifications
- ✅ Mobile-friendly
- ✅ Keyboard shortcuts (Ctrl/Cmd + K)

### Todo Features
- ✅ Create todos with title and description
- ✅ Mark todos as complete/incomplete
- ✅ Delete todos
- ✅ View all todos with timestamps
- ✅ Filter by status
- ✅ Real-time statistics

## 🏗️ Project Structure

```
todo-app/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # SQLAlchemy Todo model
│   ├── database.py            # Database initialization
│   ├── requirements.txt       # Python dependencies
│   ├── test_app.py           # Comprehensive test suite
│   ├── pytest.ini            # Pytest configuration
│   ├── .coveragerc           # Coverage configuration
│   ├── README.md             # Backend documentation
│   └── todos.db              # SQLite database (auto-generated)
├── frontend/
│   ├── index.html            # Main HTML file
│   ├── css/
│   │   └── style.css         # Responsive CSS styling
│   └── js/
│       └── app.js            # JavaScript API interactions
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd todo-app/backend
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
```

3. **Activate virtual environment:**

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

5. **Run the Flask server:**
```bash
python app.py
```

The backend API will be available at: `http://localhost:5001`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd todo-app/frontend
```

2. **Open in browser:**

Simply open `index.html` in your web browser, or use a local server:

```bash
# Using Python's built-in server
python3 -m http.server 8000
```

Then visit: `http://localhost:8000`

**Note:** Make sure the backend server is running before using the frontend!

## 📡 API Endpoints

### Base URL: `http://localhost:5001/api`

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/health` | Health check | None |
| GET | `/todos` | Get all todos | None |
| GET | `/todos/<id>` | Get specific todo | None |
| POST | `/todos` | Create new todo | `{"title": "string", "description": "string"}` |
| PUT | `/todos/<id>` | Update todo | `{"title": "string", "description": "string", "completed": boolean}` |
| DELETE | `/todos/<id>` | Delete todo | None |

### API Examples

**Create a todo:**
```bash
curl -X POST http://localhost:5001/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

**Get all todos:**
```bash
curl http://localhost:5001/api/todos
```

**Update a todo:**
```bash
curl -X PUT http://localhost:5001/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

**Delete a todo:**
```bash
curl -X DELETE http://localhost:5001/api/todos/1
```

## 🧪 Testing

### Run Tests

```bash
cd backend
source venv/bin/activate  # Activate virtual environment
pytest
```

### Run Tests with Coverage

```bash
pytest --cov=app --cov=models --cov=database --cov-report=term-missing
```

### Generate HTML Coverage Report

```bash
pytest --cov=app --cov=models --cov=database --cov-report=html
open htmlcov/index.html  # macOS
```

### Test Results

- **Total Tests:** 32
- **Passing:** 32 (100%)
- **Code Coverage:** 97.94%
- **Coverage by Module:**
  - `app.py`: 98.70%
  - `database.py`: 100%
  - `models.py`: 92.31%

## 🎨 Frontend Features

### User Interface

- **Modern Design:** Clean, gradient-based design with smooth animations
- **Responsive Layout:** Works perfectly on desktop, tablet, and mobile
- **Dark Mode Ready:** CSS variables for easy theme customization
- **Accessibility:** Semantic HTML and keyboard navigation support

### Interactions

- **Add Todos:** Simple form with title and optional description
- **Complete Todos:** Click checkbox or "Mark Complete" button
- **Delete Todos:** Confirmation dialog before deletion
- **Filter Todos:** View all, active, or completed todos
- **Statistics:** Real-time count of total, active, and completed todos

### Keyboard Shortcuts

- `Ctrl/Cmd + K`: Focus on todo input field

## 🛠️ Technology Stack

### Backend
- **Flask 3.0.0** - Web framework
- **SQLAlchemy 2.0+** - ORM
- **Flask-CORS 4.0.0** - CORS support
- **SQLite** - Database
- **Pytest 7.4.3** - Testing framework
- **pytest-cov 4.1.0** - Coverage reporting

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (vanilla, no frameworks)
- **JavaScript ES6+** - Logic (vanilla, no frameworks)
- **Fetch API** - HTTP requests

## 📊 Database Schema

### Table: `todos`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| title | TEXT | NOT NULL | Todo title |
| description | TEXT | NULLABLE | Todo description |
| completed | BOOLEAN | NOT NULL, DEFAULT 0 | Completion status |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

## 🔧 Configuration

### Backend Port

The backend runs on port 5001 by default. To change it, edit `backend/app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change port here
```

### API Base URL

If you change the backend port, update the frontend API URL in `frontend/js/app.js`:

```javascript
const API_BASE_URL = 'http://localhost:5001/api';  // Update port here
```

## 🐛 Troubleshooting

### Backend Issues

**Port 5000 already in use:**
- On macOS, AirPlay Receiver uses port 5000
- The app is configured to use port 5001 instead
- Or disable AirPlay Receiver in System Settings

**Database errors:**
- Delete `backend/todos.db` and restart the server
- The database will be recreated automatically

**Import errors:**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

### Frontend Issues

**API connection failed:**
- Ensure backend server is running on port 5001
- Check browser console for CORS errors
- Verify API_BASE_URL in `app.js` matches backend port

**Todos not loading:**
- Open browser developer tools (F12)
- Check Network tab for failed requests
- Verify backend is accessible at `http://localhost:5001/api/health`

## 📝 Development

### Adding New Features

1. **Backend:** Add new routes in `app.py`
2. **Frontend:** Update `app.js` with new API calls
3. **Tests:** Add tests in `test_app.py`
4. **Documentation:** Update this README

### Code Style

- **Backend:** Follow PEP 8 Python style guide
- **Frontend:** Use consistent indentation and naming
- **Comments:** Document complex logic

## 🚀 Deployment

### Backend Deployment

For production deployment:

1. Set `debug=False` in `app.py`
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Use PostgreSQL or MySQL instead of SQLite
4. Set up environment variables for configuration
5. Enable HTTPS

### Frontend Deployment

1. Update `API_BASE_URL` to production backend URL
2. Deploy to static hosting (Netlify, Vercel, GitHub Pages)
3. Enable HTTPS
4. Configure CORS on backend for production domain

## 📄 License

This project is open source and available under the MIT License.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🙏 Acknowledgments

- Built with Flask and vanilla JavaScript
- Inspired by modern todo applications
- Designed for learning and demonstration purposes

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the troubleshooting section
- Review the API documentation

---

**Happy Todo-ing! 📝✨**