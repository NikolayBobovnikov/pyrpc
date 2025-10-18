"""
Permissions and authorization utilities for User Service.
"""
from typing import Dict, Any

class PermissionManager:
    """Manager for handling permissions and authorization."""
    
    @staticmethod
    def is_admin(payload: Dict[str, Any]) -> bool:
        """Check if user has admin permissions."""
        return payload.get("role") == "admin"
    
    @staticmethod
    def is_user(payload: Dict[str, Any]) -> bool:
        """Check if user has user permissions."""
        return payload.get("role") == "user"
    
    @staticmethod
    def can_access_user(payload: Dict[str, Any], target_user_id: str) -> bool:
        """Check if user can access another user."""
        # Admins can access any user
        if PermissionManager.is_admin(payload):
            return True
        
        # Regular users can only access themselves
        return payload.get("user_id") == target_user_id
    
    @staticmethod
    def can_access_tenant(payload: Dict[str, Any], target_tenant_id: str) -> bool:
        """Check if user can access a tenant."""
        # Admins can access any tenant
        if PermissionManager.is_admin(payload):
            return True
        
        # Regular users can only access their own tenant
        return payload.get("tenant_id") == target_tenant_id
    
    @staticmethod
    def can_create_user(payload: Dict[str, Any]) -> bool:
        """Check if user can create a new user."""
        return PermissionManager.is_admin(payload)
    
    @staticmethod
    def can_create_tenant(payload: Dict[str, Any]) -> bool:
        """Check if user can create a new tenant."""
        return PermissionManager.is_admin(payload)
    
    @staticmethod
    def can_update_user(payload: Dict[str, Any], target_user_id: str) -> bool:
        """Check if user can update another user."""
        # Admins can update any user
        if PermissionManager.is_admin(payload):
            return True
        
        # Regular users can only update themselves
        return payload.get("user_id") == target_user_id
    
    @staticmethod
    def can_update_tenant(payload: Dict[str, Any], target_tenant_id: str) -> bool:
        """Check if user can update a tenant."""
        # Admins can update any tenant
        if PermissionManager.is_admin(payload):
            return True
        
        # Regular users cannot update tenants
        return False
    
    @staticmethod
    def can_delete_user(payload: Dict[str, Any], target_user_id: str) -> bool:
        """Check if user can delete another user."""
        # Only admins can delete users
        return PermissionManager.is_admin(payload)
    
    @staticmethod
    def can_delete_tenant(payload: Dict[str, Any], target_tenant_id: str) -> bool:
        """Check if user can delete a tenant."""
        # Only admins can delete tenants
        return PermissionManager.is_admin(payload)