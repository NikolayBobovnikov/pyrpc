"""
User management handlers for User Service.
"""
from typing import Dict, Any, Optional
from app.models.user import User
from app.database.repositories.user_repository import UserRepository
from app.auth.jwt import JWTManager
from app.auth.permissions import PermissionManager
from app.utils.validation import Validation
from app.utils.response import ResponseFormatter
from app.utils.errors import ValidationError, NotFoundError, AuthorizationError, DuplicateError
from app.middleware.auth import AuthMiddleware
from app.middleware.logging import LoggingMiddleware
from app.middleware.error import ErrorMiddleware

class UserHandler:
    """Handler for user management operations."""
    
    def __init__(self):
        self.user_repo = UserRepository()
        self.auth_middleware = AuthMiddleware()
        self.logging_middleware = LoggingMiddleware()
        self.error_middleware = ErrorMiddleware()
    
    def create(self, username: str, email: str, password: str, tenant_id: str, role: str = "user") -> Dict[str, Any]:
        """Create a new user (admin only)."""
        try:
            # Validate inputs
            if not Validation.validate_username(username):
                raise ValidationError("Username must be 3-50 characters and contain only alphanumeric characters and underscores")
            
            if not Validation.validate_email(email):
                raise ValidationError("Invalid email format")
            
            if not Validation.validate_password(password):
                raise ValidationError("Password must be at least 8 characters long")
            
            if not Validation.validate_uuid(tenant_id):
                raise ValidationError("Invalid tenant ID format")
            
            if role not in ["admin", "user"]:
                raise ValidationError("Role must be 'admin' or 'user'")
            
            # Check if user already exists
            if self.user_repo.get_by_username(username):
                raise DuplicateError("Username already exists")
            
            if self.user_repo.get_by_email(email):
                raise DuplicateError("Email already exists")
            
            # Authenticate and authorize
            # This method should only be called by admin users
            # We'll validate the token in the server middleware
            
            # Hash password
            password_hash = self._hash_password(password)
            
            # Create user
            user = User(
                username=username,
                email=email,
                password_hash=password_hash,
                tenant_id=tenant_id,
                role=role
            )
            
            # Save user
            created_user = self.user_repo.create(user)
            
            # Log successful creation
            self.logging_middleware.log_request("user.create", {
                "username": username,
                "email": email,
                "tenant_id": tenant_id,
                "role": role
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
            return self.error_middleware.handle_error(e, "user.create")
    
    def get(self, user_id: str) -> Dict[str, Any]:
        """Get a user by ID."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(user_id):
                raise ValidationError("Invalid user ID format")
            
            # Get user
            user = self.user_repo.get_by_id(user_id)
            if not user:
                raise NotFoundError("User not found")
            
            # Log successful retrieval
            self.logging_middleware.log_request("user.get", {"user_id": user_id})
            
            return ResponseFormatter.success_result({
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "tenant_id": user.tenant_id,
                "role": user.role,
                "created_at": user.created_at.isoformat(),
                "updated_at": user.updated_at.isoformat(),
                "is_active": user.is_active
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32009, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.get")
    
    def update(self, user_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update a user."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(user_id):
                raise ValidationError("Invalid user ID format")
            
            if not isinstance(updates, dict):
                raise ValidationError("Updates must be a dictionary")
            
            # Get user
            user = self.user_repo.get_by_id(user_id)
            if not user:
                raise NotFoundError("User not found")
            
            # Validate updates
            if "username" in updates:
                if not Validation.validate_username(updates["username"]):
                    raise ValidationError("Username must be 3-50 characters and contain only alphanumeric characters and underscores")
                if self.user_repo.get_by_username(updates["username"]) and updates["username"] != user.username:
                    raise DuplicateError("Username already exists")
            
            if "email" in updates:
                if not Validation.validate_email(updates["email"]):
                    raise ValidationError("Invalid email format")
                if self.user_repo.get_by_email(updates["email"]) and updates["email"] != user.email:
                    raise DuplicateError("Email already exists")
            
            if "role" in updates:
                if updates["role"] not in ["admin", "user"]:
                    raise ValidationError("Role must be 'admin' or 'user'")
            
            if "is_active" in updates and not isinstance(updates["is_active"], bool):
                raise ValidationError("is_active must be a boolean")
            
            # Update user
            user.username = updates.get("username", user.username)
            user.email = updates.get("email", user.email)
            user.role = updates.get("role", user.role)
            user.is_active = updates.get("is_active", user.is_active)
            user.updated_at = datetime.now()
            
            updated = self.user_repo.update(user)
            if not updated:
                raise Exception("Failed to update user")
            
            # Log successful update
            self.logging_middleware.log_request("user.update", {
                "user_id": user_id,
                "updates": updates
            })
            
            return ResponseFormatter.success_result({
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "tenant_id": user.tenant_id,
                "role": user.role,
                "created_at": user.created_at.isoformat(),
                "updated_at": user.updated_at.isoformat(),
                "is_active": user.is_active
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32009, str(e))
        except DuplicateError as e:
            return ResponseFormatter.error_result(-32001, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.update")
    
    def delete(self, user_id: str) -> Dict[str, Any]:
        """Delete a user (soft delete)."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(user_id):
                raise ValidationError("Invalid user ID format")
            
            # Get user
            user = self.user_repo.get_by_id(user_id)
            if not user:
                raise NotFoundError("User not found")
            
            # Delete user
            deleted = self.user_repo.delete(user_id)
            if not deleted:
                raise Exception("Failed to delete user")
            
            # Log successful deletion
            self.logging_middleware.log_request("user.delete", {"user_id": user_id})
            
            return ResponseFormatter.success_result({
                "success": True,
                "message": "User deleted successfully"
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32009, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.delete")
    
    def list(self, tenant_id: str = None, role: str = None, is_active: bool = None, page: int = 1, limit: int = 20) -> Dict[str, Any]:
        """List users with pagination."""
        try:
            # Validate inputs
            if tenant_id and not Validation.validate_uuid(tenant_id):
                raise ValidationError("Invalid tenant ID format")
            
            if role and role not in ["admin", "user"]:
                raise ValidationError("Role must be 'admin' or 'user'")
            
            if not isinstance(page, int) or page < 1:
                raise ValidationError("Page must be a positive integer")
            
            if not isinstance(limit, int) or limit < 1 or limit > 100:
                raise ValidationError("Limit must be between 1 and 100")
            
            # Get users
            users = self.user_repo.list(tenant_id=tenant_id, role=role, is_active=is_active, page=page, limit=limit)
            total = self.user_repo.count(tenant_id=tenant_id, role=role, is_active=is_active)
            
            # Log successful listing
            self.logging_middleware.log_request("user.list", {
                "tenant_id": tenant_id,
                "role": role,
                "is_active": is_active,
                "page": page,
                "limit": limit
            })
            
            return ResponseFormatter.success_result({
                "users": [ResponseFormatter.format_user_response({
                    "id": u.id,
                    "username": u.username,
                    "email": u.email,
                    "tenant_id": u.tenant_id,
                    "role": u.role,
                    "created_at": u.created_at.isoformat(),
                    "updated_at": u.updated_at.isoformat(),
                    "is_active": u.is_active
                }) for u in users],
                "pagination": {
                    "page": page,
                    "limit": limit,
                    "total": total,
                    "total_pages": (total + limit - 1) // limit
                }
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "user.list")
    
    def _hash_password(self, password: str) -> str:
        """Hash a password."""
        return PasswordHasher.hash_password(password)