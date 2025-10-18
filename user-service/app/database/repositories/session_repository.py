"""
Session repository for User Service.
"""
from typing import Optional, Dict, Any
from app.models.session import Session
from app.database.connection import DatabaseConnection
from app.config.settings import settings
import sqlite3
from datetime import datetime

class SessionRepository:
    """Repository for managing session data in the database."""
    
    def __init__(self):
        self.db = DatabaseConnection()
    
    def create(self, session: Session) -> Session:
        """Create a new session."""
        query = """
        INSERT INTO sessions (id, user_id, token, expires_at, created_at)
        VALUES (?, ?, ?, ?, ?)
        """
        params = (
            session.id,
            session.user_id,
            session.token,
            session.expires_at.isoformat(),
            session.created_at.isoformat()
        )
        
        cursor = self.db.execute_query(query, params)
        session.id = cursor.lastrowid
        return session
    
    def get_by_token(self, token: str) -> Optional[Session]:
        """Get a session by token."""
        query = "SELECT * FROM sessions WHERE token = ?"
        cursor = self.db.execute_query(query, (token,))
        row = cursor.fetchone()
        
        if row:
            return Session(
                id=row["id"],
                user_id=row["user_id"],
                token=row["token"],
                expires_at=datetime.fromisoformat(row["expires_at"]),
                created_at=datetime.fromisoformat(row["created_at"])
            )
        return None
    
    def get_by_user_id(self, user_id: str) -> Optional[Session]:
        """Get a session by user ID."""
        query = "SELECT * FROM sessions WHERE user_id = ? ORDER BY created_at DESC LIMIT 1"
        cursor = self.db.execute_query(query, (user_id,))
        row = cursor.fetchone()
        
        if row:
            return Session(
                id=row["id"],
                user_id=row["user_id"],
                token=row["token"],
                expires_at=datetime.fromisoformat(row["expires_at"]),
                created_at=datetime.fromisoformat(row["created_at"])
            )
        return None
    
    def delete(self, token: str) -> bool:
        """Delete a session."""
        query = "DELETE FROM sessions WHERE token = ?"
        cursor = self.db.execute_query(query, (token,))
        return cursor.rowcount > 0
    
    def delete_by_user_id(self, user_id: str) -> bool:
        """Delete all sessions for a user."""
        query = "DELETE FROM sessions WHERE user_id = ?"
        cursor = self.db.execute_query(query, (user_id,))
        return cursor.rowcount > 0
    
    def delete_expired(self) -> int:
        """Delete all expired sessions."""
        query = "DELETE FROM sessions WHERE expires_at < ?"
        cursor = self.db.execute_query(query, (datetime.now().isoformat(),))
        return cursor.rowcount