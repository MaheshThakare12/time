from flask import Blueprint, request, jsonify
from database.db_config import execute_query
from blueprints.auth import login_required

rooms_bp = Blueprint('rooms', __name__, url_prefix='/rooms')

@rooms_bp.route('/', methods=['GET'])
def get_all_rooms():
    """Get all rooms"""
    query = "SELECT * FROM rooms ORDER BY building, room_number"
    result = execute_query(query, fetch_all=True)
    return jsonify({'success': True, 'data': result})

@rooms_bp.route('/<int:room_id>', methods=['GET'])
def get_room(room_id):
    """Get single room"""
    query = "SELECT * FROM rooms WHERE id = ?"
    result = execute_query(query, params=(room_id,), fetch_one=True)
    if result:
        return jsonify({'success': True, 'data': result})
    return jsonify({'success': False, 'error': 'Room not found'}), 404

@rooms_bp.route('/', methods=['POST'])
@login_required
def add_room():
    """Add new room"""
    data = request.get_json()
    
    required_fields = ['room_number', 'capacity']
    for field in required_fields:
        if field not in data:
            return jsonify({'success': False, 'error': f'{field} is required'}), 400
    
    query = """
        INSERT INTO rooms (room_number, capacity, building, room_type)
        VALUES (?, ?, ?, ?)
    """
    params = (
        data['room_number'], 
        data['capacity'], 
        data.get('building', ''), 
        data.get('room_type', 'Lecture Hall')
    )
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({
            'success': True, 
            'message': 'Room added successfully',
            'room_id': result['last_id']
        }), 201
    else:
        return jsonify({'success': False, 'error': result.get('error', 'Failed to add room')}), 400

@rooms_bp.route('/<int:room_id>', methods=['PUT'])
@login_required
def update_room(room_id):
    """Update room"""
    data = request.get_json()
    
    query = """
        UPDATE rooms 
        SET room_number = ?, capacity = ?, building = ?, room_type = ?
        WHERE id = ?
    """
    params = (
        data['room_number'], 
        data['capacity'], 
        data.get('building', ''), 
        data.get('room_type', 'Lecture Hall'),
        room_id
    )
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Room updated successfully'})
    return jsonify({'success': False, 'error': 'Failed to update room'}), 400

@rooms_bp.route('/<int:room_id>', methods=['DELETE'])
@login_required
def delete_room(room_id):
    """Delete room"""
    query = "DELETE FROM rooms WHERE id = ?"
    result = execute_query(query, params=(room_id,), commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Room deleted successfully'})
    return jsonify({'success': False, 'error': 'Failed to delete room'}), 400