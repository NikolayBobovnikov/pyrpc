"""
Session model for User Service.
"""
import uuid
from datetime import datetime
from typing import Optional, Dict, Any

class Session:
    """Session model representing a user session."""
    
    def __init__(self, 
                 id: str = None,
                 user_id: str = "",
                 token: str = "",
                 expires_at: datetime = None,
                 created_at: datetime = None):
        self.id = id or str(uuid.uuid4())
        self.user_id = user_id
        self.token = token
        self.expires_at = expires_at or datetime.now()
        self.created_at = created_at or datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert session object to dictionary."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "token": self.token,
            "expires_at": self.expires_at.isoformat(),
            "created_at": self.created_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Session':
        """Create session object from dictionary."""
        return cls(
            id=data.get("id"),
            user_id=data.get("user_id", ""),
            token=data.get("token", ""),
            expires_at=datetime.fromisoformat(data["expires_at"]) if data.get("expires_at") else None,
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else None
        )
    
    def is_expired(self) -> bool:
        """Check if session has expired."""
        return datetime.now() > self.expires_at
    
    def __repr__(self):
        return f"<Session(id={self.id}, user_id='{self.user_id}', token='{self.token[:10]}...')>"