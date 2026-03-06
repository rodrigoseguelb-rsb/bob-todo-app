from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db, init_db
from models import Todo

# Initialize Flask app
app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable CORS for all routes
CORS(app)

# Initialize database
init_db(app)


# API Routes

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """
    Get all todos from the database.
    
    Returns:
        JSON: List of all todos
    """
    try:
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return jsonify([todo.to_dict() for todo in todos]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """
    Create a new todo.
    
    Expected JSON body:
        {
            "title": "Todo title",
            "description": "Optional description"
        }
    
    Returns:
        JSON: Created todo object
    """
    try:
        data = request.get_json(force=True, silent=True)
        
        # Validate required fields
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        
        # Validate title is not empty
        if not data['title'].strip():
            return jsonify({'error': 'Title cannot be empty'}), 400
        
        # Create new todo
        new_todo = Todo(
            title=data['title'],
            description=data.get('description', ''),
            completed=False
        )
        
        db.session.add(new_todo)
        db.session.commit()
        
        return jsonify(new_todo.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """
    Get a specific todo by ID.
    
    Args:
        todo_id: ID of the todo to retrieve
    
    Returns:
        JSON: Todo object or error message
    """
    try:
        todo = db.session.get(Todo, todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update an existing todo.
    
    Args:
        todo_id: ID of the todo to update
    
    Expected JSON body (all fields optional):
        {
            "title": "Updated title",
            "description": "Updated description",
            "completed": true
        }
    
    Returns:
        JSON: Updated todo object
    """
    try:
        todo = db.session.get(Todo, todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        data = request.get_json()
        
        # Update fields if provided
        if 'title' in data:
            if not data['title'].strip():
                return jsonify({'error': 'Title cannot be empty'}), 400
            todo.title = data['title']
        if 'description' in data:
            todo.description = data['description']
        if 'completed' in data:
            todo.completed = data['completed']
        
        db.session.commit()
        
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a todo by ID.
    
    Args:
        todo_id: ID of the todo to delete
    
    Returns:
        JSON: Success message
    """
    try:
        todo = db.session.get(Todo, todo_id)
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        
        db.session.delete(todo)
        db.session.commit()
        
        return jsonify({'message': 'Todo deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        JSON: Status message
    """
    return jsonify({'status': 'healthy', 'message': 'Todo API is running'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

# Made with Bob
