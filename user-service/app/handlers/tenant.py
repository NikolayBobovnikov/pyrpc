"""
Tenant management handlers for User Service.
"""
from typing import Dict, Any, Optional
from app.models.tenant import Tenant
from app.database.repositories.tenant_repository import TenantRepository
from app.auth.jwt import JWTManager
from app.auth.permissions import PermissionManager
from app.utils.validation import Validation
from app.utils.response import ResponseFormatter
from app.utils.errors import ValidationError, NotFoundError, AuthorizationError, DuplicateError
from app.middleware.auth import AuthMiddleware
from app.middleware.logging import LoggingMiddleware
from app.middleware.error import ErrorMiddleware

class TenantHandler:
    """Handler for tenant management operations."""
    
    def __init__(self):
        self.tenant_repo = TenantRepository()
        self.auth_middleware = AuthMiddleware()
        self.logging_middleware = LoggingMiddleware()
        self.error_middleware = ErrorMiddleware()
    
    def create(self, name: str, description: str = "") -> Dict[str, Any]:
        """Create a new tenant (admin only)."""
        try:
            # Validate inputs
            if not Validation.validate_string(name, min_length=1, max_length=100):
                raise ValidationError("Tenant name must be 1-100 characters")
            
            if description and not Validation.validate_string(description, max_length=500):
                raise ValidationError("Description must be 500 characters or less")
            
            # Check if tenant already exists
            # In a real system, we'd check for duplicate names
            # For now, we'll just create the tenant
            
            # Create tenant
            tenant = Tenant(
                name=name,
                description=description,
                created_by="admin"  # In a real system, this would come from the authenticated user
            )
            
            # Save tenant
            created_tenant = self.tenant_repo.create(tenant)
            
            # Log successful creation
            self.logging_middleware.log_request("tenant.create", {
                "name": name,
                "description": description
            })
            
            return ResponseFormatter.success_result({
                "id": created_tenant.id,
                "name": created_tenant.name,
                "description": created_tenant.description,
                "created_by": created_tenant.created_by,
                "created_at": created_tenant.created_at.isoformat(),
                "is_active": created_tenant.is_active
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "tenant.create")
    
    def get(self, tenant_id: str) -> Dict[str, Any]:
        """Get a tenant by ID."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(tenant_id):
                raise ValidationError("Invalid tenant ID format")
            
            # Get tenant
            tenant = self.tenant_repo.get_by_id(tenant_id)
            if not tenant:
                raise NotFoundError("Tenant not found")
            
            # Log successful retrieval
            self.logging_middleware.log_request("tenant.get", {"tenant_id": tenant_id})
            
            return ResponseFormatter.success_result({
                "id": tenant.id,
                "name": tenant.name,
                "description": tenant.description,
                "created_by": tenant.created_by,
                "created_at": tenant.created_at.isoformat(),
                "updated_at": tenant.updated_at.isoformat(),
                "is_active": tenant.is_active
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32010, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "tenant.get")
    
    def update(self, tenant_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update a tenant."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(tenant_id):
                raise ValidationError("Invalid tenant ID format")
            
            if not isinstance(updates, dict):
                raise ValidationError("Updates must be a dictionary")
            
            # Get tenant
            tenant = self.tenant_repo.get_by_id(tenant_id)
            if not tenant:
                raise NotFoundError("Tenant not found")
            
            # Validate updates
            if "name" in updates:
                if not Validation.validate_string(updates["name"], min_length=1, max_length=100):
                    raise ValidationError("Tenant name must be 1-100 characters")
            
            if "description" in updates:
                if updates["description"] and not Validation.validate_string(updates["description"], max_length=500):
                    raise ValidationError("Description must be 500 characters or less")
            
            if "is_active" in updates and not isinstance(updates["is_active"], bool):
                raise ValidationError("is_active must be a boolean")
            
            # Update tenant
            tenant.name = updates.get("name", tenant.name)
            tenant.description = updates.get("description", tenant.description)
            tenant.is_active = updates.get("is_active", tenant.is_active)
            tenant.updated_at = datetime.now()
            
            updated = self.tenant_repo.update(tenant)
            if not updated:
                raise Exception("Failed to update tenant")
            
            # Log successful update
            self.logging_middleware.log_request("tenant.update", {
                "tenant_id": tenant_id,
                "updates": updates
            })
            
            return ResponseFormatter.success_result({
                "id": tenant.id,
                "name": tenant.name,
                "description": tenant.description,
                "created_by": tenant.created_by,
                "created_at": tenant.created_at.isoformat(),
                "updated_at": tenant.updated_at.isoformat(),
                "is_active": tenant.is_active
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32010, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "tenant.update")
    
    def delete(self, tenant_id: str) -> Dict[str, Any]:
        """Delete a tenant (soft delete)."""
        try:
            # Validate inputs
            if not Validation.validate_uuid(tenant_id):
                raise ValidationError("Invalid tenant ID format")
            
            # Get tenant
            tenant = self.tenant_repo.get_by_id(tenant_id)
            if not tenant:
                raise NotFoundError("Tenant not found")
            
            # Delete tenant
            deleted = self.tenant_repo.delete(tenant_id)
            if not deleted:
                raise Exception("Failed to delete tenant")
            
            # Log successful deletion
            self.logging_middleware.log_request("tenant.delete", {"tenant_id": tenant_id})
            
            return ResponseFormatter.success_result({
                "success": True,
                "message": "Tenant deleted successfully"
            })
            
        except ValidationError as e:
            return ResponseFormatter.error_result(-32602, str(e))
        except NotFoundError as e:
            return ResponseFormatter.error_result(-32010, str(e))
        except Exception as e:
            return self.error_middleware.handle_error(e, "tenant.delete")
    
    def list(self, is_active: bool = None, page: int = 1, limit: int = 20) -> Dict[str, Any]:
        """List tenants with pagination."""
        try:
            # Validate inputs
            if is_active is not None and not isinstance(is_active, bool):
                raise ValidationError("is_active must be a boolean")
            
            if not isinstance(page, int) or page < 1:
                raise ValidationError("Page must be a positive integer")
            
            if not isinstance(limit, int) or limit < 1 or limit > 100:
                raise ValidationError("Limit must be between 1 and 100")
            
            # Get tenants
            tenants = self.tenant_repo.list(is_active=is_active, page=page, limit=limit)
            total = self.tenant_repo.count(is_active=is_active)
            
            # Log successful listing
            self.logging_middleware.log_request("tenant.list", {
                "is_active": is_active,
                "page": page,
                "limit": limit
            })
            
            return ResponseFormatter.success_result({
                "tenants": [ResponseFormatter.format_tenant_response({
                    "id": t.id,
                    "name": t.name,
                    "description": t.description,
                    "created_at": t.created_at.isoformat(),
                    "updated_at": t.updated_at.isoformat(),
                    "is_active": t.is_active
                }) for t in tenants],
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
            return self.error_middleware.handle_error(e, "tenant.list")