"""
Main application entry point for User Service.
"""
import os
from app.config.logging import setup_logging
from app.server import create_server

# Set up logging
logger = setup_logging()

def main():
    """Main application entry point."""
    logger.info("Starting User Service...")
    
    # Create and run the server
    server = create_server()
    
    try:
        server.start()
    except KeyboardInterrupt:
        logger.info("Shutting down User Service...")
    except Exception as e:
        logger.error(f"Error starting server: {e}")
        raise

if __name__ == "__main__":
    main()