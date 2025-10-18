"""
Response formatting utilities for User Service.
"""
from typing import Any, Dict

class ResponseFormatter:
    """Utility for formatting JSON-RPC responses."""
    
    @staticmethod
    def success_result(result: Any) -> Dict[str, Any]:
        """Create a successful JSON-RPC response."""
        return {
            "jsonrpc": "2.0",
            "result": result,
            "id": 1
        }
    
    @staticmethod
    def error_result(error_code: int, error_message: str, error_data: Any = None) -> Dict[str, Any]:
        """Create an error JSON-RPC response."""
        error_obj = {
            "code": error_code,
            "message": error_message
        }
        if error_data is not None:
            error_obj["data"] = error_data
            
        return {
            "jsonrpc": "2.0",
            "error": error_obj,
            "id": 1
        }
    
    @staticmethod
    def pagination_response(data: list, page: int, limit: int, total: int) -> Dict[str, Any]:
        """Create a paginated response."""
        return {
            "data": data,
            "pagination": {
                "page": page,
                "limit": limit,
                "total": total,
                "total_pages": (total + limit - 1) // limit
            }
        }
    
    @staticmethod
    def format_user_response(user: dict) -> dict:
        """Format user response for API."""
        return {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"],
            "tenant_id": user["tenant_id"],
            "role": user["role"],
            "created_at": user["created_at"],
            "updated_at": user["updated_at"],
            "is_active": user["is_active"]
        }
    
    @staticmethod
    def format_tenant_response(tenant: dict) -> dict:
        """Format tenant response for API."""
        return {
            "id": tenant["id"],
            "name": tenant["name"],
            "description": tenant["description"],
            "created_by": tenant["created_by"],
            "created_at": tenant["created_at"],
            "updated_at": tenant["updated_at"],
            "is_active": tenant["is_active"]
        }