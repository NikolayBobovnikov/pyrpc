"""
Custom JSON-RPC test client for User Service.
"""
import json
import requests
from typing import Dict, Any, Optional

class JSONRPCClient:
    """Custom JSON-RPC client for testing the User Service."""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json"
        })
    
    def call(self, method: str, params: Dict[str, Any], id: str = "1") -> Dict[str, Any]:
        """Make a JSON-RPC call."""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": id
        }
        
        response = self.session.post(self.base_url, json=payload)
        return response.json()
    
    def register(self, username: str, email: str, password: str, tenant_id: str = None) -> Dict[str, Any]:
        """Register a new user."""
        return self.call("user.register", {
            "username": username,
            "email": email,
            "password": password,
            "tenant_id": tenant_id
        })
    
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """Login a user."""
        return self.call("user.login", {
            "username": username,
            "password": password
        })
    
    def logout(self, token: str) -> Dict[str, Any]:
        """Logout a user."""
        return self.call("user.logout", {
            "token": token
        })
    
    def validate_session(self, token: str) -> Dict[str, Any]:
        """Validate a session token."""
        return self.call("user.validate_session", {
            "token": token
        })
    
    def get(self, user_id: str) -> Dict[str, Any]:
        """Get a user by ID."""
        return self.call("user.get", {
            "user_id": user_id
        })
    
    def update(self, user_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update a user."""
        return self.call("user.update", {
            "user_id": user_id,
            **updates
        })
    
    def delete(self, user_id: str) -> Dict[str, Any]:
        """Delete a user."""
        return self.call("user.delete", {
            "user_id": user_id
        })
    
    def create_tenant(self, name: str, description: str) -> Dict[str, Any]:
        """Create a tenant."""
        return self.call("tenant.create", {
            "name": name,
            "description": description
        })
    
    def get_tenant(self, tenant_id: str) -> Dict[str, Any]:
        """Get a tenant by ID."""
        return self.call("tenant.get", {
            "tenant_id": tenant_id
        })
    
    def update_tenant(self, tenant_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update a tenant."""
        return self.call("tenant.update", {
            "tenant_id": tenant_id,
            **updates
        })
    
    def delete_tenant(self, tenant_id: str) -> Dict[str, Any]:
        """Delete a tenant."""
        return self.call("tenant.delete", {
            "tenant_id": tenant_id
        })
    
    def list_users(self, tenant_id: str = None, role: str = None, is_active: bool = None, page: int = 1, limit: int = 20) -> Dict[str, Any]:
        """List users with pagination."""
        return self.call("user.list", {
            "tenant_id": tenant_id,
            "role": role,
            "is_active": is_active,
            "page": page,
            "limit": limit
        })