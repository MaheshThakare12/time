from flask import Blueprint, request, jsonify, session
from database.db_config import execute_query
from werkzeug.security import check_password_hash
import functools

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

def login_required(f):
    """Decorator to require login for routes"""
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'success': False, 'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['POST'])
def login():
    """Admin login"""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'success': False, 'error': 'Username and password required'}), 400
    
    # Simple password check (in production, use proper hashing)
    if username == 'admin' and password == 'admin123':
        session['user_id'] = 1
        session['username'] = username
        return jsonify({
            'success': True, 
            'message': 'Login successful',
            'user': {'username': username, 'role': 'admin'}
        })
    else:
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@auth_bp.route('/check', methods=['GET'])
def check_auth():
    """Check if user is authenticated"""
    if 'user_id' in session:
        return jsonify({
            'authenticated': True,
            'user': {'username': session.get('username'), 'role': 'admin'}
        })
    return jsonify({'authenticated': False})