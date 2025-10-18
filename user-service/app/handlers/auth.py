"""
Authentication handlers for User Service.
"""
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from app.models.user import User
from app.models.session import Session
from app.database.repositories.user_repository import UserRepository
from app.database.repositories.session_repository import SessionRepository
from app.auth.password import PasswordHasher
from app.auth.jwt import JWTManager
from app.auth.permissions import PermissionManager
from app.utils.validation import Validation
from app.utils.response import ResponseFormatter
from app.utils.errors import ValidationError, DuplicateError, AuthenticationError
from app.middleware.auth import AuthMiddleware
from app.middleware.logging import LoggingMiddleware
from app.middleware.error import ErrorMiddleware

class AuthHandler:
    """Handler for authentication-related operations."""
    
    def __init__(self):
        self.user_repo = UserRepository()
        self.session_repo = SessionRepository()
        self.auth_middleware = AuthMiddleware()
        self.logging_middleware = LoggingMiddleware()
        self.error_middleware = ErrorMiddleware()
    
    def register(self, username: str, email: str, password: str, tenant_id: str = None) -> Dict[str, Any]:
        """Register a new user."""
        try:
            # Validate inputs
            if not Validation.validate_username(username):
                raise ValidationError("Username must be 3-50 characters and contain only alphanumeric characters and underscores")
            
            if not Validation.validate_email(email):
                raise ValidationError("Invalid email format")
            
            if not Validation.validate_password(password):
                raise ValidationError("Password must be at least 8 characters long")
            
            # Check if user already exists
            if self.user_repo.get_by_username(username):
                raise DuplicateError("Username already exists")
            
            if self.user_repo.get_by_email(email):
                raise DuplicateError("Email already exists")
            
            # Hash password
            password_hash = PasswordHasher.hash_password(password)
            
            # Create user
            user = User(
                username=username,
                email=email,
                password_hash=password_hash,
                tenant_id=tenant_id or str(uuid.uuid4()),
                role="user"
            )
            
            # Create tenant if not provided
            if not tenant_id:
                # In a real system, we'd create a tenant here
                # For now, we'll just use a UUID
                pass
            
            # Save user
            created_user = self.user_repo.create(user)
            
            # Log successful registration
            self.logging_middleware.log_request("user.register", {
                "username": username,
                "email": email,
                "tenant_id": tenant_id
            })
            
            return ResponseFormatter.success_result({
                "user_id": created_user.id,
                "username": created_user.username,
                "email": created_user.email,
                "tenant_id": created_user.tenant_id,
                "role": created_user.role,
                "created_at": created_user.created_at.isoformat()
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except DuplicateError as e:
            return ResponseFormatter.error_result(-32001, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.register")
    
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """Authenticate user and create session."""
        try:
            # Validate inputs
            if not username or not password:
                raise ValidationError("Username and password are required")
            
            # Find user
            user = self.user_repo.get_by_username(username)
            if not user:
                raise AuthenticationError("Invalid credentials")
            
            # Verify password
            if not PasswordHasher.verify_password(password, user.password_hash):
                raise AuthenticationError("Invalid credentials")
            
            # Check if user is active
            if not user.is_active:
                raise AuthenticationError("Account disabled")
            
            # Create session token
            token = JWTManager.create_token(
                user_id=user.id,
                username=user.username,
                role=user.role,
                tenant_id=user.tenant_id
            )
            
            # Create session record
            session = Session(
                user_id=user.id,
                token=token,
                expires_at=datetime.now() + timedelta(hours=24)
            )
            self.session_repo.create(session)
            
            # Log successful login
            self.logging_middleware.log_request("user.login", {
                "username": username
            })
            
            return ResponseFormatter.success_result({
                "session_id": session.id,
                "token": token,
                "user_id": user.id,
                "username": user.username,
                "role": user.role,
                "tenant_id": user.tenant_id,
                "expires_at": session.expires_at.isoformat()
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except AuthenticationError as e:
            return ResponseFormatter.error_result(-32004, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.login")
    
    def logout(self, token: str) -> Dict[str, Any]:
        """Logout user and invalidate session."""
        try:
            # Validate token
            if not token:
                raise ValidationError("Token is required")
            
            # Delete session
            if not self.session_repo.delete(token):
                raise AuthenticationError("Invalid session token")
            
            # Log logout
            self.logging_middleware.log_request("user.logout", {"token": token[:10] + "..."})
            
            return ResponseFormatter.success_result({
                "success": True,
                "message": "Logged out successfully"
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except AuthenticationError as e:
            return ResponseFormatter.error_result(-32006, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.logout")
    
    def validate_session(self, token: str) -> Dict[str, Any]:
        """Validate session token."""
        try:
            # Validate token
            if not token:
                raise ValidationError("Token is required")
            
            # Authenticate token
            payload = self.auth_middleware.authenticate(token)
            if not payload:
                raise AuthenticationError("Invalid session token")
            
            # Check if session has expired
            session = self.session_repo.get_by_token(token)
            if session and session.is_expired():
                raise AuthenticationError("Session expired")
            
            # Return validated payload
            return ResponseFormatter.success_result({
                "valid": True,
                "user_id": payload["user_id"],
                "username": payload["username"],
                "role": payload["role"],
                "tenant_id": payload["tenant_id"],
                "expires_at": (datetime.now() + timedelta(hours=24)).isoformat()
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except AuthenticationError as e:
            return ResponseFormatter.error_result(-32006, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.validate_session")