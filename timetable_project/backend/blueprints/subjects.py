from flask import Blueprint, request, jsonify
from database.db_config import execute_query
from blueprints.auth import login_required

subjects_bp = Blueprint('subjects', __name__, url_prefix='/subjects')

@subjects_bp.route('/', methods=['GET'])
def get_all_subjects():
    """Get all subjects"""
    query = """
        SELECT s.*, d.name as department_name, d.code as department_code
        FROM subjects s
        INNER JOIN departments d ON s.department_id = d.id
        ORDER BY s.name
    """
    result = execute_query(query, fetch_all=True)
    return jsonify({'success': True, 'data': result})

@subjects_bp.route('/<int:subject_id>', methods=['GET'])
def get_subject(subject_id):
    """Get single subject"""
    query = """
        SELECT s.*, d.name as department_name
        FROM subjects s
        INNER JOIN departments d ON s.department_id = d.id
        WHERE s.id = ?
    """
    result = execute_query(query, params=(subject_id,), fetch_one=True)
    if result:
        return jsonify({'success': True, 'data': result})
    return jsonify({'success': False, 'error': 'Subject not found'}), 404

@subjects_bp.route('/', methods=['POST'])
@login_required
def add_subject():
    """Add new subject"""
    data = request.get_json()
    
    required_fields = ['name', 'code', 'department_id']
    for field in required_fields:
        if field not in data:
            return jsonify({'success': False, 'error': f'{field} is required'}), 400
    
    query = """
        INSERT INTO subjects (name, code, credits, department_id)
        VALUES (?, ?, ?, ?)
    """
    params = (data['name'], data['code'], data.get('credits', 3), data['department_id'])
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({
            'success': True, 
            'message': 'Subject added successfully',
            'subject_id': result['last_id']
        }), 201
    else:
        return jsonify({'success': False, 'error': result.get('error', 'Failed to add subject')}), 400

@subjects_bp.route('/<int:subject_id>', methods=['PUT'])
@login_required
def update_subject(subject_id):
    """Update subject"""
    data = request.get_json()
    
    query = """
        UPDATE subjects 
        SET name = ?, code = ?, credits = ?, department_id = ?
        WHERE id = ?
    """
    params = (data['name'], data['code'], data.get('credits', 3), data['department_id'], subject_id)
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Subject updated successfully'})
    return jsonify({'success': False, 'error': 'Failed to update subject'}), 400

@subjects_bp.route('/<int:subject_id>', methods=['DELETE'])
@login_required
def delete_subject(subject_id):
    """Delete subject"""
    query = "DELETE FROM subjects WHERE id = ?"
    result = execute_query(query, params=(subject_id,), commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Subject deleted successfully'})
    return jsonify({'success': False, 'error': 'Failed to delete subject'}), 400