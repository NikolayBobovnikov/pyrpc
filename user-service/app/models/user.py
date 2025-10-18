"""
User model for User Service.
"""
import uuid
from datetime import datetime
from typing import Optional, Dict, Any

class User:
    """User model representing a user in the system."""
    
    def __init__(self, 
                 id: str = None,
                 username: str = "",
                 email: str = "",
                 password_hash: str = "",
                 tenant_id: str = "",
                 role: str = "user",
                 created_at: datetime = None,
                 updated_at: datetime = None,
                 is_active: bool = True):
        self.id = id or str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.tenant_id = tenant_id
        self.role = role
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
        self.is_active = is_active
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert user object to dictionary."""
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "tenant_id": self.tenant_id,
            "role": self.role,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "is_active": self.is_active
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        """Create user object from dictionary."""
        return cls(
            id=data.get("id"),
            username=data.get("username", ""),
            email=data.get("email", ""),
            password_hash=data.get("password_hash", ""),
            tenant_id=data.get("tenant_id", ""),
            role=data.get("role", "user"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else None,
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else None,
            is_active=data.get("is_active", True)
        )
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"