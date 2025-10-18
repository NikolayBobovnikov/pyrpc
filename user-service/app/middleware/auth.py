"""
Authentication middleware for User Service.
"""
from typing import Dict, Any, Optional
from app.config.settings import settings
from app.auth.jwt import JWTManager
from app.auth.permissions import PermissionManager
from app.database.repositories.session_repository import SessionRepository
from app.database.repositories.user_repository import UserRepository
from app.models.user import User
from app.models.session import Session
from app.config.logging import setup_logging

logger = setup_logging()

class AuthMiddleware:
    """Middleware for handling authentication and authorization."""
    
    def __init__(self):
        self.session_repo = SessionRepository()
        self.user_repo = UserRepository()
    
    def authenticate(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Authenticate a request using JWT token.
        Returns user payload if authenticated, None otherwise.
        """
        if not token:
            return None
        
        try:
            # Validate JWT token
            payload = JWTManager.validate_token(token)
            
            # Verify session exists and is valid
            session = self.session_repo.get_by_token(token)
            if not session:
                logger.warning(f"Invalid session token: {token[:10]}...")
                return None
            
            # Check if session has expired
            if session.is_expired():
                logger.warning(f"Expired session token: {token[:10]}...")
                return None
            
            # Verify user still exists and is active
            user = self.user_repo.get_by_id(payload["user_id"])
            if not user or not user.is_active:
                logger.warning(f"User not found or inactive: {payload['user_id']}")
                return None
            
            # Return the validated payload
            return payload
            
        except Exception as e:
            logger.warning(f"Authentication failed: {str(e)}")
            return None
    
    def authorize(self, payload: Dict[str, Any], required_role: str = None) -> bool:
        """
        Authorize a request based on user role.
        Returns True if authorized, False otherwise.
        """
        if not payload:
            return False
        
        # Check role if required
        if required_role:
            if required_role == "admin" and not PermissionManager.is_admin(payload):
                return False
            elif required_role == "user" and not PermissionManager.is_user(payload):
                return False
        
        return True
    
    def get_user_from_token(self, token: str) -> Optional[User]:
        """
        Get user object from JWT token.
        Returns User object if authenticated, None otherwise.
        """
        payload = self.authenticate(token)
        if not payload:
            return None
        
        return self.user_repo.get_by_id(payload["user_id"])