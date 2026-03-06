# Todo App - Flask Backend

A RESTful API backend for a todo application built with Flask and SQLAlchemy.

## Features

- ✅ Create, Read, Update, Delete (CRUD) operations for todos
- ✅ SQLite database for persistent storage
- ✅ CORS enabled for frontend integration
- ✅ RESTful API design
- ✅ Todo model with title, description, completion status, and timestamps

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Navigate to the backend directory:
```bash
cd todo-app/backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated

2. Run the Flask application:
```bash
python app.py
```

3. The API will be available at: `http://localhost:5000`

4. Test the health check endpoint:
```bash
curl http://localhost:5000/api/health
```

## API Endpoints

### Base URL: `http://localhost:5000/api`

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/todos` | Get all todos | None |
| GET | `/todos/<id>` | Get a specific todo | None |
| POST | `/todos` | Create a new todo | `{"title": "string", "description": "string"}` |
| PUT | `/todos/<id>` | Update a todo | `{"title": "string", "description": "string", "completed": boolean}` |
| DELETE | `/todos/<id>` | Delete a todo | None |
| GET | `/health` | Health check | None |

## API Examples

### Get all todos
```bash
curl http://localhost:5000/api/todos
```

### Create a new todo
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### Update a todo
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a todo
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Database

The application uses SQLite with the following schema:

**Table: todos**
- `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
- `title` (STRING, NOT NULL)
- `description` (TEXT, NULLABLE)
- `completed` (BOOLEAN, DEFAULT FALSE)
- `created_at` (DATETIME, DEFAULT CURRENT_TIMESTAMP)

The database file (`todos.db`) is automatically created in the backend directory when you first run the application.

## Project Structure

```
backend/
├── app.py              # Main Flask application with API routes
├── models.py           # SQLAlchemy Todo model
├── database.py         # Database initialization
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── todos.db           # SQLite database (created automatically)
```

## Development

### Running in Debug Mode

The application runs in debug mode by default, which provides:
- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

### Deactivating Virtual Environment

When you're done working:
```bash
deactivate

## Testing

The application includes comprehensive unit tests with high code coverage.

### Running Tests

1. Make sure your virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

2. Run all tests:
```bash
pytest
```

3. Run tests with coverage report:
```bash
pytest --cov=app --cov=models --cov=database --cov-report=term-missing
```

4. Run tests with HTML coverage report:
```bash
pytest --cov=app --cov=models --cov=database --cov-report=html
```
Then open `htmlcov/index.html` in your browser to view the detailed coverage report.

5. Run specific test class:
```bash
pytest test_app.py::TestCreateTodo -v
```

6. Run specific test:
```bash
pytest test_app.py::TestCreateTodo::test_create_todo_with_title_only -v
```

### Test Coverage

The test suite includes:
- **50+ test cases** covering all API endpoints
- **90%+ code coverage** across all modules
- Tests for success scenarios, error handling, and edge cases
- Integration tests for complete CRUD workflows

**Test Categories:**
- Health check endpoint tests
- GET /api/todos (list all todos)
- GET /api/todos/<id> (get single todo)
- POST /api/todos (create todo)
- PUT /api/todos/<id> (update todo)
- DELETE /api/todos/<id> (delete todo)
- Integration scenarios
- Edge cases and boundary conditions

### Continuous Integration

The pytest configuration (`pytest.ini`) is set to:
- Fail if coverage drops below 90%
- Generate both terminal and HTML coverage reports
- Use verbose output for better debugging

```

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to any available port
```

### Database Issues
If you encounter database issues, you can delete `todos.db` and restart the application to create a fresh database.

### Import Errors
Make sure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Next Steps

- Connect the frontend to this API
- Add input validation
- Implement authentication (for multi-user support)
- Add pagination for large todo lists
- Implement filtering and search functionality