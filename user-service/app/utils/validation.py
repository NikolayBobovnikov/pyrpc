"""
Validation utilities for User Service.
"""
import re
from typing import Any

class Validation:
    """Utility class for input validation."""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Validate username format."""
        # Username: 3-50 characters, alphanumeric and underscores only
        if not username or len(username) < 3 or len(username) > 50:
            return False
        return re.match(r'^[a-zA-Z0-9_]+$', username) is not None
    
    @staticmethod
    def validate_password(password: str) -> bool:
        """Validate password format."""
        # Password: at least 8 characters
        return len(password) >= 8
    
    @staticmethod
    def validate_uuid(uuid_str: str) -> bool:
        """Validate UUID format."""
        pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
        return re.match(pattern, uuid_str.lower()) is not None
    
    @staticmethod
    def validate_string(value: Any, min_length: int = 0, max_length: int = None) -> bool:
        """Validate string length."""
        if not isinstance(value, str):
            return False
        if len(value) < min_length:
            return False
        if max_length is not None and len(value) > max_length:
            return False
        return True
    
    @staticmethod
    def validate_integer(value: Any, min_value: int = None, max_value: int = None) -> bool:
        """Validate integer value."""
        if not isinstance(value, int):
            return False
        if min_value is not None and value < min_value:
            return False
        if max_value is not None and value > max_value:
            return False
        return True
    
    @staticmethod
    def validate_boolean(value: Any) -> bool:
        """Validate boolean value."""
        return isinstance(value, bool)