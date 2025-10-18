"""
User repository for User Service.
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from app.models.user import User
from app.database.connection import DatabaseConnection
from app.config.settings import settings
import sqlite3

class UserRepository:
    """Repository for managing user data in the database."""
    
    def __init__(self):
        self.db = DatabaseConnection()
    
    def create(self, user: User) -> User:
        """Create a new user."""
        query = """
        INSERT INTO users (id, username, email, password_hash, tenant_id, role, created_at, updated_at, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (
            user.id,
            user.username,
            user.email,
            user.password_hash,
            user.tenant_id,
            user.role,
            user.created_at.isoformat(),
            user.updated_at.isoformat(),
            user.is_active
        )
        
        self.db.execute_query(query, params)
        return user
    
    def get_by_id(self, user_id: str) -> Optional[User]:
        """Get a user by ID."""
        query = "SELECT * FROM users WHERE id = ? AND is_active = 1"
        rows = self.db.execute_query(query, (user_id,))
        
        if rows:
            row = rows[0]  # Get the first row from the result
            return User(
                id=row["id"],
                username=row["username"],
                email=row["email"],
                password_hash=row["password_hash"],
                tenant_id=row["tenant_id"],
                role=row["role"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            )
        return None
    
    def get_by_username(self, username: str) -> Optional[User]:
        """Get a user by username."""
        query = "SELECT * FROM users WHERE username = ? AND is_active = 1"
        rows = self.db.execute_query(query, (username,))
        
        if rows:
            row = rows[0]  # Get the first row from the result
            return User(
                id=row["id"],
                username=row["username"],
                email=row["email"],
                password_hash=row["password_hash"],
                tenant_id=row["tenant_id"],
                role=row["role"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            )
        return None
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Get a user by email."""
        query = "SELECT * FROM users WHERE email = ? AND is_active = 1"
        rows = self.db.execute_query(query, (email,))
        
        if rows:
            row = rows[0]  # Get the first row from the result
            return User(
                id=row["id"],
                username=row["username"],
                email=row["email"],
                password_hash=row["password_hash"],
                tenant_id=row["tenant_id"],
                role=row["role"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            )
        return None
    
    def update(self, user: User) -> bool:
        """Update a user."""
        query = """
        UPDATE users 
        SET username = ?, email = ?, password_hash = ?, tenant_id = ?, role = ?, 
            updated_at = ?, is_active = ?
        WHERE id = ?
        """
        params = (
            user.username,
            user.email,
            user.password_hash,
            user.tenant_id,
            user.role,
            user.updated_at.isoformat(),
            user.is_active,
            user.id
        )
        
        cursor = self.db.execute_query(query, params)
        return cursor.rowcount > 0
    
    def delete(self, user_id: str) -> bool:
        """Soft delete a user."""
        query = "UPDATE users SET is_active = 0 WHERE id = ?"
        cursor = self.db.execute_query(query, (user_id,))
        return cursor.rowcount > 0
    
    def list(self, tenant_id: Optional[str] = None, role: Optional[str] = None,
             is_active: Optional[bool] = None, page: int = 1, limit: int = 20) -> List[User]:
        """List users with filtering and pagination."""
        base_query = "SELECT * FROM users WHERE is_active = 1"
        params = []
        
        if tenant_id is not None:
            base_query += " AND tenant_id = ?"
            params.append(tenant_id)
        
        if role is not None:
            base_query += " AND role = ?"
            params.append(role)
        
        if is_active is not None:
            base_query += " AND is_active = ?"
            params.append(is_active)
        
        base_query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, (page - 1) * limit])
        
        rows = self.db.execute_query(base_query, params)
        
        users = []
        for row in rows:
            users.append(User(
                id=row["id"],
                username=row["username"],
                email=row["email"],
                password_hash=row["password_hash"],
                tenant_id=row["tenant_id"],
                role=row["role"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"]),
                is_active=bool(row["is_active"])
            ))
        
        return users
    
    def count(self, tenant_id: Optional[str] = None, role: Optional[str] = None,
              is_active: Optional[bool] = None) -> int:
        """Count users with filtering."""
        base_query = "SELECT COUNT(*) FROM users WHERE is_active = 1"
        params = []
        
        if tenant_id is not None:
            base_query += " AND tenant_id = ?"
            params.append(tenant_id)
        
        if role is not None:
            base_query += " AND role = ?"
            params.append(role)
        
        if is_active is not None:
            base_query += " AND is_active = ?"
            params.append(is_active)
        
        rows = self.db.execute_query(base_query, params)
        return rows[0][0]  # Get the count from the first row, first column