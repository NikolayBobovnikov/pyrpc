"""
Tenant model for User Service.
"""
import uuid
from datetime import datetime
from typing import Optional, Dict, Any

class Tenant:
    """Tenant model representing a tenant in the system."""
    
    def __init__(self, 
                 id: str = None,
                 name: str = "",
                 description: str = "",
                 created_by: str = "",
                 created_at: datetime = None,
                 updated_at: datetime = None,
                 is_active: bool = True):
        self.id = id or str(uuid.uuid4())
        self.name = name
        self.description = description
        self.created_by = created_by
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
        self.is_active = is_active
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert tenant object to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "is_active": self.is_active
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Tenant':
        """Create tenant object from dictionary."""
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            description=data.get("description", ""),
            created_by=data.get("created_by", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else None,
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else None,
            is_active=data.get("is_active", True)
        )
    
    def __repr__(self):
        return f"<Tenant(id={self.id}, name='{self.name}')>"