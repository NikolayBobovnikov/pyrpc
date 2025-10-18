"""
Password hashing utilities for User Service.
"""
import hashlib
import secrets
from app.config.settings import settings

class PasswordHasher:
    """Utility for hashing and verifying passwords."""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash a password using SHA-256 with salt."""
        # Generate a random salt
        salt = secrets.token_hex(16)
        
        # Combine password with salt and hash
        password_salt = password + salt
        hashed = hashlib.sha256(password_salt.encode()).hexdigest()
        
        # Return salt and hash combined
        return f"{salt}${hashed}"
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """Verify a password against a hashed password."""
        try:
            # Split salt and hash
            salt, stored_hash = hashed_password.split('$')
            
            # Hash the provided password with the same salt
            password_salt = password + salt
            computed_hash = hashlib.sha256(password_salt.encode()).hexdigest()
            
            # Compare hashes
            return computed_hash == stored_hash
        except ValueError:
            return False
    
    @staticmethod
    def generate_password(length: int = 12) -> str:
        """Generate a random password."""
        alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
        return ''.join(secrets.choice(alphabet) for _ in range(length))