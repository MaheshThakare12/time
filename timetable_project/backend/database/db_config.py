import mariadb
import sys
from config import Config

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = mariadb.connect(
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            database=Config.DB_NAME
        )
        return conn
    except mariadb.Error as e:
        print(f"Error connecting to MariaDB: {e}")
        sys.exit(1)

def execute_query(query, params=None, fetch_one=False, fetch_all=False, commit=False):
    """Execute a query and return results"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if commit:
            conn.commit()
            result = {'success': True, 'affected_rows': cursor.rowcount, 'last_id': cursor.lastrowid}
        elif fetch_one:
            result = cursor.fetchone()
        elif fetch_all:
            result = cursor.fetchall()
        else:
            result = None
            
        return result
    except mariadb.Error as e:
        conn.rollback()
        return {'success': False, 'error': str(e)}
    finally:
        cursor.close()
        conn.close()

def call_procedure(proc_name, params=None):
    """Call a stored procedure"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        if params:
            placeholders = ', '.join(['%s' for _ in params])
            query = f"CALL {proc_name}({placeholders})"
            cursor.execute(query, tuple(params))
        else:
            cursor.execute(f"CALL {proc_name}()")
        
        # Fetch all results
        results = cursor.fetchall()
        
        # Clear any remaining results
        while cursor.nextset():
            pass
        
        conn.commit()
        return {'success': True, 'data': results}
    except mariadb.Error as e:
        try:
            conn.rollback()
        except:
            pass
        return {'success': False, 'error': str(e)}
    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass