"""
JWT token management for User Service.
"""
import jwt
import datetime
from app.config.settings import settings
from typing import Dict, Any

class JWTManager:
    """Manager for creating and validating JWT tokens."""
    
    @staticmethod
    def create_token(user_id: str, username: str, role: str, tenant_id: str) -> str:
        """Create a JWT token for a user."""
        payload = {
            "user_id": user_id,
            "username": username,
            "role": role,
            "tenant_id": tenant_id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=settings.JWT_EXPIRATION_HOURS),
            "iat": datetime.datetime.utcnow()
        }
        
        token = jwt.encode(payload, settings.JWT_SECRET, algorithm="HS256")
        return token
    
    @staticmethod
    def validate_token(token: str) -> Dict[str, Any]:
        """Validate a JWT token and return the payload."""
        try:
            payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception("Token has expired")
        except jwt.InvalidTokenError:
            raise Exception("Invalid token")
    
    @staticmethod
    def get_user_id_from_token(token: str) -> str:
        """Extract user ID from a JWT token."""
        payload = JWTManager.validate_token(token)
        return payload["user_id"]
    
    @staticmethod
    def get_username_from_token(token: str) -> str:
        """Extract username from a JWT token."""
        payload = JWTManager.validate_token(token)
        return payload["username"]
    
    @staticmethod
    def get_role_from_token(token: str) -> str:
        """Extract role from a JWT token."""
        payload = JWTManager.validate_token(token)
        return payload["role"]
    
    @staticmethod
    def get_tenant_id_from_token(token: str) -> str:
        """Extract tenant ID from a JWT token."""
        payload = JWTManager.validate_token(token)
        return payload["tenant_id"]