from flask import Blueprint, request, jsonify
from database.db_config import execute_query, call_procedure
from blueprints.auth import login_required

timetable_bp = Blueprint('timetable', __name__, url_prefix='/timetable')

@timetable_bp.route('/departments', methods=['GET'])
def get_departments():
    """Get all departments"""
    query = "SELECT * FROM departments ORDER BY name"
    result = execute_query(query, fetch_all=True)
    return jsonify({'success': True, 'data': result})

@timetable_bp.route('/timeslots', methods=['GET'])
def get_timeslots():
    """Get all timeslots"""
    query = "SELECT * FROM timeslots ORDER BY FIELD(day, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'), start_time"
    result = execute_query(query, fetch_all=True)
    return jsonify({'success': True, 'data': result})

@timetable_bp.route('/', methods=['POST'])
@login_required
def create_timetable_entry():
    """Create new timetable entry (triggers will check for clashes)"""
    data = request.get_json()
    
    required_fields = ['faculty_id', 'subject_id', 'room_id', 'timeslot_id', 'semester', 'section', 'academic_year']
    for field in required_fields:
        if field not in data:
            return jsonify({'success': False, 'error': f'{field} is required'}), 400
    
    query = """
        INSERT INTO timetable (faculty_id, subject_id, room_id, timeslot_id, semester, section, academic_year)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """
    params = (
        data['faculty_id'],
        data['subject_id'],
        data['room_id'],
        data['timeslot_id'],
        data['semester'],
        data['section'],
        data['academic_year']
    )
    
    result = execute_query(query, params=params, commit=True)
    
    if result.get('success'):
        return jsonify({
            'success': True,
            'message': 'Timetable entry created successfully',
            'timetable_id': result['last_id']
        }), 201
    else:
        # Return the error from trigger (clash detected)
        error_message = result.get('error', 'Failed to create timetable entry')
        return jsonify({'success': False, 'error': error_message}), 400

@timetable_bp.route('/view', methods=['GET'])
def view_timetable():
    """View timetable with filters"""
    semester = request.args.get('semester')
    section = request.args.get('section')
    academic_year = request.args.get('academic_year', '2024-25')
    
    if semester and section:
        # Use stored procedure
        result = call_procedure('get_timetable_by_section', [int(semester), section, academic_year])
        if result.get('success'):
            return jsonify({'success': True, 'data': result['data']})
        return jsonify({'success': False, 'error': result.get('error')}), 400
    else:
        # Get all timetable entries
        query = """
            SELECT 
                t.id,
                f.name AS faculty_name,
                s.name AS subject_name,
                s.code AS subject_code,
                r.room_number,
                r.building,
                ts.day,
                ts.start_time,
                ts.end_time,
                ts.slot_name,
                t.semester,
                t.section,
                t.academic_year
            FROM timetable t
            INNER JOIN faculty f ON t.faculty_id = f.id
            INNER JOIN subjects s ON t.subject_id = s.id
            INNER JOIN rooms r ON t.room_id = r.id
            INNER JOIN timeslots ts ON t.timeslot_id = ts.id
            WHERE t.academic_year = ?
            ORDER BY t.semester, t.section, 
                FIELD(ts.day, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'),
                ts.start_time
        """
        result = execute_query(query, params=(academic_year,), fetch_all=True)
        return jsonify({'success': True, 'data': result})

@timetable_bp.route('/faculty/<int:faculty_id>', methods=['GET'])
def get_faculty_schedule(faculty_id):
    """Get faculty schedule using stored procedure"""
    academic_year = request.args.get('academic_year', '2024-25')
    
    result = call_procedure('get_faculty_schedule', [faculty_id, academic_year])
    
    if result.get('success'):
        return jsonify({'success': True, 'data': result['data']})
    return jsonify({'success': False, 'error': result.get('error')}), 400

@timetable_bp.route('/clashes', methods=['GET'])
def detect_clashes():
    """Detect all clashes using stored procedure"""
    academic_year = request.args.get('academic_year', '2024-25')
    
    result = call_procedure('detect_all_clashes', [academic_year])
    
    if result.get('success'):
        return jsonify({'success': True, 'data': result['data']})
    return jsonify({'success': False, 'error': result.get('error')}), 400

@timetable_bp.route('/analytics/room-utilization', methods=['GET'])
def room_utilization():
    """Get room utilization statistics"""
    academic_year = request.args.get('academic_year', '2024-25')
    
    result = call_procedure('get_room_utilization', [academic_year])
    
    if result.get('success'):
        return jsonify({'success': True, 'data': result['data']})
    return jsonify({'success': False, 'error': result.get('error')}), 400

@timetable_bp.route('/analytics/faculty-workload', methods=['GET'])
def faculty_workload():
    """Get faculty workload analysis"""
    academic_year = request.args.get('academic_year', '2024-25')
    
    result = call_procedure('get_faculty_workload', [academic_year])
    
    if result.get('success'):
        return jsonify({'success': True, 'data': result['data']})
    return jsonify({'success': False, 'error': result.get('error')}), 400

@timetable_bp.route('/<int:timetable_id>', methods=['DELETE'])
@login_required
def delete_timetable_entry(timetable_id):
    """Delete timetable entry"""
    query = "DELETE FROM timetable WHERE id = ?"
    result = execute_query(query, params=(timetable_id,), commit=True)
    
    if result.get('success'):
        return jsonify({'success': True, 'message': 'Timetable entry deleted successfully'})
    return jsonify({'success': False, 'error': 'Failed to delete timetable entry'}), 400