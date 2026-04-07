from flask import Flask, session
from flask_cors import CORS
from config import Config

# Import blueprints
from blueprints.auth import auth_bp
from blueprints.faculty import faculty_bp
from blueprints.subjects import subjects_bp
from blueprints.rooms import rooms_bp
from blueprints.timetable import timetable_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS
    CORS(app, supports_credentials=True, origins=['*'])
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(faculty_bp)
    app.register_blueprint(subjects_bp)
    app.register_blueprint(rooms_bp)
    app.register_blueprint(timetable_bp)
    
    @app.route('/')
    def index():
        return {
            'message': 'Timetable Clash Detector API',
            'version': '1.0',
            'endpoints': {
                'auth': '/auth/login, /auth/logout, /auth/check',
                'faculty': '/faculty/',
                'subjects': '/subjects/',
                'rooms': '/rooms/',
                'timetable': '/timetable/',
                'analytics': '/timetable/analytics/room-utilization, /timetable/analytics/faculty-workload'
            }
        }
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)