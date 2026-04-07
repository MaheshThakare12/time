from flask import Blueprint, request, jsonify
from database.db_config import execute_query
from blueprints.auth import login_required

faculty_bp = Blueprint('faculty', __name__, url_prefix='/faculty')

@faculty_bp.route('/', methods=['GET'])
def get_all_faculty():
    """Get all faculty members"""
    query = """
        SELECT f.*, d.name as department_name, d.code as department_code
        FROM faculty f
        INNER JOIN departments d ON f.department_id = d.id
        ORDER BY f.name
    """
    result = execute_query(query, fetch_all=True)
    return jsonify({'success': True, 'data': result})

@faculty_bp.route('/<int:faculty_id>', methods=['GET'])
def get_faculty(faculty_id):
    """Get single faculty member"""
    query = """
        SELECT f.*, d.name as department_name
        FROM faculty f
        INNER JOIN departments d ON f.department_id = d.id
        WHERE f.id = ?
    """
    result = execute_query(query, params=(faculty_id,), fetch_one=True)
    if result:
        return jsonify({'success': True, 'data': result})
    return jsonify({'success': False, 'error': 'Faculty not found'}), 404

@faculty_bp.route('/', methods=['POST'])
@login_required
def add_faculty():
    """Add new faculty member"""
    data = request.get_json()
    
    required_fields = ['name', 'email', 'department_id']
    for field in required_fields:
        if field not in data:
            return jsonify({'success': False, 'error': f'{field} is required'}), 400
    
    query = """
        INSERT INTO faculty (name, email, phone, department_id)
        VALUES (?, ?, ?, ?)
    """
    params = (data['name'], data['email'], data.get('phone', ''), data['department_id'])
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({
            'success': True, 
            'message': 'Faculty added successfully',
            'faculty_id': result['last_id']
        }), 201
    else:
        return jsonify({'success': False, 'error': result.get('error', 'Failed to add faculty')}), 400

@faculty_bp.route('/<int:faculty_id>', methods=['PUT'])
@login_required
def update_faculty(faculty_id):
    """Update faculty member"""
    data = request.get_json()
    
    query = """
        UPDATE faculty 
        SET name = ?, email = ?, phone = ?, department_id = ?
        WHERE id = ?
    """
    params = (data['name'], data['email'], data.get('phone', ''), data['department_id'], faculty_id)
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Faculty updated successfully'})
    return jsonify({'success': False, 'error': 'Failed to update faculty'}), 400

@faculty_bp.route('/<int:faculty_id>', methods=['DELETE'])
@login_required
def delete_faculty(faculty_id):
    """Delete faculty member"""
    query = "DELETE FROM faculty WHERE id = ?"
    result = execute_query(query, params=(faculty_id,), commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Faculty deleted successfully'})
    return jsonify({'success': False, 'error': 'Failed to delete faculty'}), 400