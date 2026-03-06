import pytest
import json
from app import app, db
from models import Todo


@pytest.fixture
def client():
    """
    Create a test client for the Flask application.
    Uses an in-memory SQLite database for testing.
    """
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()


@pytest.fixture
def sample_todo(client):
    """
    Create a sample todo for testing.
    """
    with app.app_context():
        todo = Todo(
            title="Test Todo",
            description="Test Description",
            completed=False
        )
        db.session.add(todo)
        db.session.commit()
        return todo.id


class TestHealthEndpoint:
    """Test cases for the health check endpoint."""
    
    def test_health_check(self, client):
        """Test that health check endpoint returns correct status."""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'message' in data


class TestGetTodos:
    """Test cases for GET /api/todos endpoint."""
    
    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_todos_with_data(self, client, sample_todo):
        """Test getting todos when database has data."""
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]['title'] == "Test Todo"
        assert data[0]['description'] == "Test Description"
        assert data[0]['completed'] is False
        assert 'id' in data[0]
        assert 'created_at' in data[0]
    
    def test_get_multiple_todos(self, client):
        """Test getting multiple todos."""
        with app.app_context():
            todo1 = Todo(title="Todo 1", description="Desc 1", completed=False)
            todo2 = Todo(title="Todo 2", description="Desc 2", completed=True)
            todo3 = Todo(title="Todo 3", description="Desc 3", completed=False)
            db.session.add_all([todo1, todo2, todo3])
            db.session.commit()
        
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 3


class TestGetSingleTodo:
    """Test cases for GET /api/todos/<id> endpoint."""
    
    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a specific todo that exists."""
        response = client.get(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == sample_todo
        assert data['title'] == "Test Todo"
        assert data['description'] == "Test Description"
    
    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist."""
        response = client.get('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'


class TestCreateTodo:
    """Test cases for POST /api/todos endpoint."""
    
    def test_create_todo_with_title_only(self, client):
        """Test creating a todo with only title."""
        payload = {'title': 'New Todo'}
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Todo'
        assert data['description'] == ''
        assert data['completed'] is False
        assert 'id' in data
        assert 'created_at' in data
    
    def test_create_todo_with_all_fields(self, client):
        """Test creating a todo with all fields."""
        payload = {
            'title': 'Complete Todo',
            'description': 'This is a complete todo'
        }
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'Complete Todo'
        assert data['description'] == 'This is a complete todo'
        assert data['completed'] is False
    
    def test_create_todo_without_title(self, client):
        """Test creating a todo without title (should fail)."""
        payload = {'description': 'No title'}
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Title is required'
    
    def test_create_todo_with_empty_json(self, client):
        """Test creating a todo with empty JSON."""
        response = client.post(
            '/api/todos',
            data=json.dumps({}),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_todo_with_no_json(self, client):
        """Test creating a todo without JSON body."""
        response = client.post('/api/todos')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_todo_with_empty_title(self, client):
        """Test creating a todo with empty title string."""
        payload = {'title': '   '}
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'empty' in data['error'].lower()


class TestUpdateTodo:
    """Test cases for PUT /api/todos/<id> endpoint."""
    
    def test_update_todo_title(self, client, sample_todo):
        """Test updating only the title of a todo."""
        payload = {'title': 'Updated Title'}
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Title'
        assert data['description'] == 'Test Description'  # Unchanged
        assert data['completed'] is False  # Unchanged
    
    def test_update_todo_description(self, client, sample_todo):
        """Test updating only the description of a todo."""
        payload = {'description': 'Updated Description'}
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Test Todo'  # Unchanged
        assert data['description'] == 'Updated Description'
        assert data['completed'] is False  # Unchanged
    
    def test_update_todo_completed_status(self, client, sample_todo):
        """Test updating the completed status of a todo."""
        payload = {'completed': True}
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] is True
        assert data['title'] == 'Test Todo'  # Unchanged
        assert data['description'] == 'Test Description'  # Unchanged
    
    def test_update_todo_all_fields(self, client, sample_todo):
        """Test updating all fields of a todo."""
        payload = {
            'title': 'Completely Updated',
            'description': 'New description',
            'completed': True
        }
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Completely Updated'
        assert data['description'] == 'New description'
        assert data['completed'] is True
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist."""
        payload = {'title': 'Updated'}
        response = client.put(
            '/api/todos/999',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'
    
    def test_update_todo_with_empty_payload(self, client, sample_todo):
        """Test updating a todo with empty payload (should succeed with no changes)."""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({}),
            content_type='application/json'
        )
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Test Todo'  # Unchanged
        assert data['description'] == 'Test Description'  # Unchanged
        assert data['completed'] is False  # Unchanged
    
    def test_update_todo_with_empty_title(self, client, sample_todo):
        """Test updating a todo with empty title string."""
        payload = {'title': '   '}
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'empty' in data['error'].lower()


class TestDeleteTodo:
    """Test cases for DELETE /api/todos/<id> endpoint."""
    
    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting a todo that exists."""
        response = client.delete(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        assert data['message'] == 'Todo deleted successfully'
        
        # Verify todo is actually deleted
        get_response = client.get(f'/api/todos/{sample_todo}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist."""
        response = client.delete('/api/todos/999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
        assert data['error'] == 'Todo not found'
    
    def test_delete_todo_twice(self, client, sample_todo):
        """Test deleting the same todo twice."""
        # First deletion should succeed
        response1 = client.delete(f'/api/todos/{sample_todo}')
        assert response1.status_code == 200
        
        # Second deletion should fail
        response2 = client.delete(f'/api/todos/{sample_todo}')
        assert response2.status_code == 404


class TestIntegrationScenarios:
    """Integration test cases covering multiple operations."""
    
    def test_full_crud_lifecycle(self, client):
        """Test complete CRUD lifecycle of a todo."""
        # Create
        create_payload = {
            'title': 'Integration Test Todo',
            'description': 'Testing full lifecycle'
        }
        create_response = client.post(
            '/api/todos',
            data=json.dumps(create_payload),
            content_type='application/json'
        )
        assert create_response.status_code == 201
        todo_id = json.loads(create_response.data)['id']
        
        # Read
        read_response = client.get(f'/api/todos/{todo_id}')
        assert read_response.status_code == 200
        read_data = json.loads(read_response.data)
        assert read_data['title'] == 'Integration Test Todo'
        
        # Update
        update_payload = {'completed': True}
        update_response = client.put(
            f'/api/todos/{todo_id}',
            data=json.dumps(update_payload),
            content_type='application/json'
        )
        assert update_response.status_code == 200
        update_data = json.loads(update_response.data)
        assert update_data['completed'] is True
        
        # Delete
        delete_response = client.delete(f'/api/todos/{todo_id}')
        assert delete_response.status_code == 200
        
        # Verify deletion
        verify_response = client.get(f'/api/todos/{todo_id}')
        assert verify_response.status_code == 404
    
    def test_create_multiple_and_list(self, client):
        """Test creating multiple todos and listing them."""
        todos = [
            {'title': 'Todo 1', 'description': 'First'},
            {'title': 'Todo 2', 'description': 'Second'},
            {'title': 'Todo 3', 'description': 'Third'}
        ]
        
        for todo in todos:
            response = client.post(
                '/api/todos',
                data=json.dumps(todo),
                content_type='application/json'
            )
            assert response.status_code == 201
        
        list_response = client.get('/api/todos')
        assert list_response.status_code == 200
        data = json.loads(list_response.data)
        assert len(data) == 3


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_create_todo_with_very_long_title(self, client):
        """Test creating a todo with a very long title."""
        long_title = 'A' * 500
        payload = {'title': long_title}
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == long_title
    
    def test_create_todo_with_special_characters(self, client):
        """Test creating a todo with special characters."""
        payload = {
            'title': 'Todo with special chars: !@#$%^&*()',
            'description': 'Description with émojis 🎉🎊'
        }
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == payload['title']
        assert data['description'] == payload['description']
    
    def test_update_todo_toggle_completed_multiple_times(self, client, sample_todo):
        """Test toggling completed status multiple times."""
        for i in range(5):
            completed = i % 2 == 0
            payload = {'completed': completed}
            response = client.put(
                f'/api/todos/{sample_todo}',
                data=json.dumps(payload),
                content_type='application/json'
            )
            assert response.status_code == 200
            data = json.loads(response.data)
            assert data['completed'] == completed


class TestErrorHandling:
    """Test error handling and exception paths."""
    
    def test_get_todos_exception_handling(self, client, monkeypatch):
        """Test exception handling in get_todos endpoint."""
        def mock_query_error(*args, **kwargs):
            raise Exception("Database error")
        
        with app.app_context():
            monkeypatch.setattr('app.Todo.query', mock_query_error)
            response = client.get('/api/todos')
            assert response.status_code == 500
            data = json.loads(response.data)
            assert 'error' in data
    
    def test_get_single_todo_exception_handling(self, client, monkeypatch):
        """Test exception handling in get_todo endpoint."""
        def mock_get_error(*args, **kwargs):
            raise Exception("Database error")
        
        with app.app_context():
            monkeypatch.setattr('app.db.session.get', mock_get_error)
            response = client.get('/api/todos/1')
            assert response.status_code == 500
            data = json.loads(response.data)
            assert 'error' in data
    
    def test_create_todo_exception_handling(self, client, monkeypatch):
        """Test exception handling in create_todo endpoint."""
        def mock_commit_error():
            raise Exception("Database commit error")
        
        with app.app_context():
            monkeypatch.setattr('app.db.session.commit', mock_commit_error)
            payload = {'title': 'Test Todo'}
            response = client.post(
                '/api/todos',
                data=json.dumps(payload),
                content_type='application/json'
            )
            assert response.status_code == 500
            data = json.loads(response.data)
            assert 'error' in data
    
    def test_update_todo_exception_handling(self, client, sample_todo, monkeypatch):
        """Test exception handling in update_todo endpoint."""
        def mock_commit_error():
            raise Exception("Database commit error")
        
        with app.app_context():
            monkeypatch.setattr('app.db.session.commit', mock_commit_error)
            payload = {'title': 'Updated'}
            response = client.put(
                f'/api/todos/{sample_todo}',
                data=json.dumps(payload),
                content_type='application/json'
            )
            assert response.status_code == 500
            data = json.loads(response.data)
            assert 'error' in data
    
    def test_delete_todo_exception_handling(self, client, sample_todo, monkeypatch):
        """Test exception handling in delete_todo endpoint."""
        def mock_commit_error():
            raise Exception("Database commit error")
        
        with app.app_context():
            monkeypatch.setattr('app.db.session.commit', mock_commit_error)
            response = client.delete(f'/api/todos/{sample_todo}')
            assert response.status_code == 500
            data = json.loads(response.data)
            assert 'error' in data


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--cov=app', '--cov=models', '--cov=database', '--cov-report=term-missing'])

# Made with Bob
