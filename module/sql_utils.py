import sqlite3
import os
from module.config import DATABASE_PATH

def execute_sql_query(query: str):
    try:
        # 1. Convert your standard file path into a SQLite URI
        # We must make it an absolute path for URIs to work reliably
        absolute_path = os.path.abspath(DATABASE_PATH)
        db_uri = f"file:{absolute_path}?mode=ro" 
        
        # 2. Tell sqlite3 to use the URI mode
        with sqlite3.connect(db_uri, uri=True) as conn:
            cursor = conn.cursor()
            
            # Since the connection is read-only, ANY write/delete command 
            # will immediately throw a sqlite3.Error. We don't even need 
            # a complicated if/else block to check for "SELECT" anymore.
            cursor.execute(query)
            
            rows = cursor.fetchall()
            if cursor.description: # Check if the query returned columns
                col_names = [description[0] for description in cursor.description]
                return rows, col_names
            else:
                return [], []
                
    except sqlite3.Error as e:
        # If the LLM tries to DELETE, it triggers an error here.
        # We return the error so the LLM knows it messed up and can try again.
        return f"Database Error: {str(e)}. Reminder: You only have read access.", []

def get_current_schema():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()

        schema = ""

        for table in tables:
            table_name = table[0]
            cursor.execute(f"PRAGMA table_info({table_name})")
            cols = cursor.fetchall()
            schema += f"- {table_name}({', '.join([col[1] for col in cols])})\n"
        return schema.strip()