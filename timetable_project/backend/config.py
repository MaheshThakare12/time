import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'timetable-secret-key-2024'
    
    # MySQL Database Configuration
    DB_HOST = 'localhost'
    DB_USER = 'root'
    DB_PASSWORD = ''
    DB_NAME = 'timetable_db'
    DB_PORT = 3306
    
    # Flask Configuration
    DEBUG = True
    JSON_SORT_KEYS = False