"""
Custom exceptions for User Service.
"""
class UserError(Exception):
    """Base exception for user-related errors."""
    def __init__(self, message: str, code: int = -32000):
        self.message = message
        self.code = code
        super().__init__(self.message)

class ValidationError(UserError):
    """Exception for validation errors."""
    def __init__(self, message: str):
        super().__init__(message, -32602)

class AuthenticationError(UserError):
    """Exception for authentication errors."""
    def __init__(self, message: str):
        super().__init__(message, -32006)

class AuthorizationError(UserError):
    """Exception for authorization errors."""
    def __init__(self, message: str):
        super().__init__(message, -32008)

class NotFoundError(UserError):
    """Exception for not found errors."""
    def __init__(self, message: str):
        super().__init__(message, -32009)

class DuplicateError(UserError):
    """Exception for duplicate entry errors."""
    def __init__(self, message: str):
        super().__init__(message, -32001)

class DatabaseError(UserError):
    """Exception for database errors."""
    def __init__(self, message: str):
        super().__init__(message, -32603)

class ServiceError(UserError):
    """Exception for service errors."""
    def __init__(self, message: str):
        super().__init__(message, -32603)