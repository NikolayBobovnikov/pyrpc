"""
Logging middleware for User Service.
"""
import time
import json
from app.config.logging import setup_logging

logger = setup_logging()

class LoggingMiddleware:
    """Middleware for logging requests and responses."""
    
    def log_request(self, method: str, params: dict, user_id: str = None):
        """Log an incoming request."""
        log_data = {
            "method": method,
            "params": params,
            "user_id": user_id,
            "timestamp": time.time()
        }
        logger.info(f"Request: {json.dumps(log_data, default=str)}")
    
    def log_response(self, method: str, result: dict, duration: float, user_id: str = None):
        """Log an outgoing response."""
        log_data = {
            "method": method,
            "result": result,
            "duration_seconds": duration,
            "user_id": user_id,
            "timestamp": time.time()
        }
        logger.info(f"Response: {json.dumps(log_data, default=str)}")
    
    def log_error(self, method: str, error: str, user_id: str = None):
        """Log an error response."""
        log_data = {
            "method": method,
            "error": error,
            "user_id": user_id,
            "timestamp": time.time()
        }
        logger.error(f"Error: {json.dumps(log_data, default=str)}")