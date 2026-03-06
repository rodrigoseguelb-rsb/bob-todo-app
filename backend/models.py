from datetime import datetime
from database import db

class Todo(db.Model):
    """
    Todo model representing a task in the database.
    
    Attributes:
        id: Unique identifier for the todo
        title: Short title/summary of the todo
        description: Detailed description of the todo
        completed: Boolean indicating if the todo is completed
        created_at: Timestamp when the todo was created
    """
    __tablename__ = 'todos'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        """
        Convert the Todo object to a dictionary for JSON serialization.
        
        Returns:
            dict: Dictionary representation of the todo
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        """String representation of the Todo object."""
        return f'<Todo {self.id}: {self.title}>'

# Made with Bob
