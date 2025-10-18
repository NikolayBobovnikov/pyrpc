"""
Database connection module for User Service.
"""
import os
import sqlite3
from app.config.settings import settings

class DatabaseConnection:
    """Database connection manager for User Service."""
    
    def __init__(self):
        self.db_path = settings.DATABASE_URL.replace("sqlite:///", "")
        self._create_database_if_not_exists()
    
    def _create_database_if_not_exists(self):
        """Create the database file and directories if they don't exist."""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
        
        # Create empty database file if it doesn't exist
        if not os.path.exists(self.db_path):
            with open(self.db_path, 'w'):
                pass
        
        # Initialize database schema
        self._initialize_schema()
    
    def _initialize_schema(self):
        """Initialize the database schema from migration files."""
        # Get the path to the migrations directory
        migrations_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'migrations')
        
        # Read and execute the initial schema
        schema_file = os.path.join(migrations_dir, '001_initial_schema.sql')
        if os.path.exists(schema_file):
            with open(schema_file, 'r') as f:
                schema_sql = f.read()
            
            conn = sqlite3.connect(self.db_path)
            try:
                cursor = conn.cursor()
                cursor.executescript(schema_sql)
                conn.commit()
            except Exception as e:
                conn.rollback()
                raise e
            finally:
                conn.close()
    
    def get_connection(self):
        """Get a database connection."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    def execute_query(self, query, params=None):
        """Execute a query and return the result."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            conn.commit()
            # Fetch all results before closing the connection
            if query.strip().upper().startswith('SELECT'):
                result = cursor.fetchall()
            else:
                # For INSERT, UPDATE, DELETE queries, return the cursor
                # so we can access rowcount
                result = cursor
            return result
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def execute_many(self, query, params_list):
        """Execute a query with multiple parameter sets."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.executemany(query, params_list)
            conn.commit()
            return cursor
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _clear_database(self):
        """Clear all data from the database while preserving the schema."""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            # Get all table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            # Disable foreign key constraints temporarily
            cursor.execute("PRAGMA foreign_keys = OFF;")
            
            # Delete all data from each table
            for table in tables:
                table_name = table[0]
                if table_name != "sqlite_sequence":  # Skip sqlite_sequence
                    cursor.execute(f"DELETE FROM {table_name};")
            
            # Re-enable foreign key constraints
            cursor.execute("PRAGMA foreign_keys = ON;")
            
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()