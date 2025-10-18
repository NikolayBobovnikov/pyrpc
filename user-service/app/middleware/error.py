"""
Error handling middleware for User Service.
"""
from typing import Dict, Any
from app.config.logging import setup_logging

logger = setup_logging()

class ErrorMiddleware:
    """Middleware for handling errors and returning consistent responses."""
    
    @staticmethod
    def handle_error(error: Exception, method: str) -> Dict[str, Any]:
        """
        Handle an error and return a standardized error response.
        """
        # Log the error
        logger.error(f"Error in {method}: {str(error)}")
        
        # Return standardized error response
        return {
            "error": {
                "code": -32603,  # Internal error
                "message": "Internal server error",
                "data": str(error)
            }
        }
    
    @staticmethod
    def handle_validation_error(error: str, method: str) -> Dict[str, Any]:
        """
        Handle a validation error and return a standardized response.
        """
        # Log the validation error
        logger.warning(f"Validation error in {method}: {error}")
        
        # Return standardized validation error response
        return {
            "error": {
                "code": -32602,  # Invalid params
                "message": "Invalid parameters",
                "data": error
            }
        }
    
    @staticmethod
    def handle_auth_error(error: str, method: str) -> Dict[str, Any]:
        """
        Handle an authentication/authorization error and return a standardized response.
        """
        # Log the authentication error
        logger.warning(f"Authentication error in {method}: {error}")
        
        # Return standardized authentication error response
        return {
            "error": {
                "code": -32006,  # Invalid session
                "message": "Authentication required",
                "data": error
            }
        }
    
    @staticmethod
    def handle_not_found_error(error: str, method: str) -> Dict[str, Any]:
        """
        Handle a not found error and return a standardized response.
        """
        # Log the not found error
        logger.warning(f"Not found error in {method}: {error}")
        
        # Return standardized not found error response
        return {
            "error": {
                "code": -32009,  # User not found
                "message": "Resource not found",
                "data": error
            }
        }
    
    @staticmethod
    def handle_permission_error(error: str, method: str) -> Dict[str, Any]:
        """
        Handle a permission error and return a standardized response.
        """
        # Log the permission error
        logger.warning(f"Permission error in {method}: {error}")
        
        # Return standardized permission error response
        return {
            "error": {
                "code": -32008,  # Insufficient permissions
                "message": "Insufficient permissions",
                "data": error
            }
        }