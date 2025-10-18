"""
JSON-RPC server implementation for User Service.
"""
import json
import os
import threading
import time
from jsonrpclib.SimpleJSONRPCServer import SimpleJSONRPCServer
from app.config.settings import settings
from app.config.logging import setup_logging
from app.handlers.auth import AuthHandler
from app.handlers.user import UserHandler
from app.handlers.tenant import TenantHandler

logger = setup_logging()

class UserServer:
    """JSON-RPC server for User Service."""
    
    def __init__(self):
        self.server = SimpleJSONRPCServer(
            (settings.SERVER_HOST, settings.SERVER_PORT),
            logRequests=False
        )
        self._register_handlers()
        self.is_running = False
    
    def _register_handlers(self):
        """Register all JSON-RPC handlers."""
        # System methods
        self.server.register_function(self._list_methods, "system.listMethods")
        
        # Authentication handlers
        self.server.register_function(AuthHandler().register, "user.register")
        self.server.register_function(AuthHandler().login, "user.login")
        self.server.register_function(AuthHandler().logout, "user.logout")
        self.server.register_function(AuthHandler().validate_session, "user.validate_session")
        
        # User management handlers
        self.server.register_function(UserHandler().create, "user.create")
        self.server.register_function(UserHandler().get, "user.get")
        self.server.register_function(UserHandler().update, "user.update")
        self.server.register_function(UserHandler().delete, "user.delete")
        self.server.register_function(UserHandler().list, "user.list")
        
        # Tenant management handlers
        self.server.register_function(TenantHandler().create, "tenant.create")
        self.server.register_function(TenantHandler().get, "tenant.get")
        self.server.register_function(TenantHandler().update, "tenant.update")
        self.server.register_function(TenantHandler().delete, "tenant.delete")
        self.server.register_function(TenantHandler().list, "tenant.list")
        
        logger.info("All JSON-RPC handlers registered")
    
    def _list_methods(self):
        """List all available JSON-RPC methods."""
        return list(self.server.funcs.keys())
    
    def start(self):
        """Start the server in a non-blocking way."""
        if not self.is_running:
            # Start server in a separate thread using serve_forever
            self.server_thread = threading.Thread(target=self.server.serve_forever, daemon=True)
            self.server_thread.start()
            # Give server a moment to bind to port
            time.sleep(0.1)
            self.is_running = True
            logger.info(f"Starting JSON-RPC server on http://{settings.SERVER_HOST}:{settings.SERVER_PORT}")
    
    def stop(self):
        """Stop the server."""
        if self.is_running:
            self.server.shutdown()
            self.server.server_close()
            self.is_running = False
            logger.info("Stopping JSON-RPC server")

def create_server():
    """Create and return a UserServer instance."""
    return UserServer()