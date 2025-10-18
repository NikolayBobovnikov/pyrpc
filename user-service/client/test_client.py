#!/usr/bin/env python3
"""
JSON-RPC Client for Testing User Service
"""
import json
import requests
import logging
from typing import Dict, Any, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class JSONRPCClient:
    def __init__(self, base_url: str = "http://localhost:8000/jsonrpc"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        self.auth_token = None
    
    def set_auth_token(self, token: str):
        """Set authentication token for subsequent requests"""
        self.auth_token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    def call(self, method: str, params: Optional[Any] = None, request_id: str = "1") -> Dict[str, Any]:
        """Make a JSON-RPC 2.0 call"""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": request_id
        }
        
        logger.info(f"Calling {method} with params: {params}")
        
        try:
            response = self.session.post(self.base_url, json=payload)
            response_data = response.json()
            
            if "error" in response_data:
                logger.error(f"RPC Error: {response_data['error']}")
                return response_data
            
            logger.info(f"Success: {response_data.get('result', 'No result')}")
            return response_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"HTTP Request failed: {e}")
            return {"error": {"code": -32300, "message": f"Network error: {str(e)}"}}
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            return {"error": {"code": -32700, "message": f"Invalid JSON response: {str(e)}"}}
    
    def register_user(self, username: str, email: str, password: str) -> Dict[str, Any]:
        """Register a new user"""
        return self.call(
            "user.register",
            {
                "username": username,
                "email": email,
                "password": password
            }
        )
    
    def login_user(self, username: str, password: str) -> Dict[str, Any]:
        """Login a user and get auth token"""
        response = self.call(
            "user.login",
            {
                "username": username,
                "password": password
            }
        )
        
        if "result" in response and "token" in response["result"]:
            self.set_auth_token(response["result"]["token"])
        
        return response
    
    def get_user(self, user_id: int) -> Dict[str, Any]:
        """Get user details"""
        return self.call("user.get", {"user_id": user_id})
    
    def update_user(self, user_id: int, **kwargs) -> Dict[str, Any]:
        """Update user details"""
        return self.call("user.update", {"user_id": user_id, **kwargs})
    
    def delete_user(self, user_id: int) -> Dict[str, Any]:
        """Delete a user"""
        return self.call("user.delete", {"user_id": user_id})
    
    def create_tenant(self, name: str, description: str = "") -> Dict[str, Any]:
        """Create a new tenant"""
        return self.call(
            "tenant.create",
            {
                "name": name,
                "description": description
            }
        )
    
    def get_tenant(self, tenant_id: int) -> Dict[str, Any]:
        """Get tenant details"""
        return self.call("tenant.get", {"tenant_id": tenant_id})
    
    def update_tenant(self, tenant_id: int, **kwargs) -> Dict[str, Any]:
        """Update tenant details"""
        return self.call("tenant.update", {"tenant_id": tenant_id, **kwargs})
    
    def delete_tenant(self, tenant_id: int) -> Dict[str, Any]:
        """Delete a tenant"""
        return self.call("tenant.delete", {"tenant_id": tenant_id})

def main():
    """Main function to test the User Service"""
    client = JSONRPCClient()
    
    print("=== JSON-RPC User Service Test Client ===\n")
    
    # Test user registration
    print("1. Testing user registration...")
    register_result = client.register_user(
        "testuser",
        "testuser@example.com",
        "securepassword123"
    )
    print(f"Registration result: {register_result}\n")
    
    # Test user login
    print("2. Testing user login...")
    login_result = client.login_user("testuser", "securepassword123")
    print(f"Login result: {login_result}\n")
    
    # Test getting user info
    if "result" in login_result and "user_id" in login_result["result"]:
        user_id = login_result["result"]["user_id"]
        print(f"3. Testing get_user for user_id {user_id}...")
        get_user_result = client.get_user(user_id)
        print(f"Get user result: {get_user_result}\n")
        
        # Test updating user
        print(f"4. Testing update_user for user_id {user_id}...")
        update_result = client.update_user(user_id, email="updated@example.com")
        print(f"Update result: {update_result}\n")
        
        # Test creating tenant
        print("5. Testing tenant creation...")
        tenant_result = client.create_tenant("Test Tenant", "A test tenant for demonstration")
        print(f"Tenant creation result: {tenant_result}\n")
        
        if "result" in tenant_result and "tenant_id" in tenant_result["result"]:
            tenant_id = tenant_result["result"]["tenant_id"]
            print(f"6. Testing get_tenant for tenant_id {tenant_id}...")
            get_tenant_result = client.get_tenant(tenant_id)
            print(f"Get tenant result: {get_tenant_result}\n")
            
            print(f"7. Testing update_tenant for tenant_id {tenant_id}...")
            update_tenant_result = client.update_tenant(tenant_id, description="Updated description")
            print(f"Update tenant result: {update_tenant_result}\n")
            
            print(f"8. Testing delete_tenant for tenant_id {tenant_id}...")
            delete_tenant_result = client.delete_tenant(tenant_id)
            print(f"Delete tenant result: {delete_tenant_result}\n")
    
    print("Test client execution completed.")

if __name__ == "__main__":
    main()