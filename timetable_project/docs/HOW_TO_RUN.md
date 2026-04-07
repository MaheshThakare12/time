# Timetable Clash Detector - How to Run

## Prerequisites
- Python 3.8+
- MariaDB/MySQL Server
- Web Browser

## Step 1: Database Setup

### Start MySQL/MariaDB Server
```bash
sudo service mariadb start
```

### Import Database Schema and Data
```bash
cd /app/timetable_project/database

# Import schema
mariadb -u root < schema.sql

# Import triggers
mariadb -u root < triggers.sql

# Import stored procedures
mariadb -u root < procedures.sql

# Import sample data
mariadb -u root < sample_data.sql
```

### Verify Database Setup
```bash
mariadb -u root timetable_db -e "SHOW TABLES;"
```

You should see 8 tables:
- users
- departments
- faculty
- subjects
- rooms
- timeslots
- timetable
- faculty_subjects

## Step 2: Install Backend Dependencies

```bash
cd /app/timetable_project/backend
pip install -r requirements.txt
```

## Step 3: Run Flask Server

```bash
cd /app/timetable_project/backend
python app.py
```

The server will start on `http://localhost:5000`

## Step 4: Open Frontend

### Option 1: Direct File Access
Open `/app/timetable_project/frontend/index.html` in your web browser

### Option 2: Using Python HTTP Server
```bash
cd /app/timetable_project/frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser

## Step 5: Login

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

## Features to Demonstrate

### 1. Faculty Management
- Navigate to Faculty page
- Add new faculty members
- View all faculty with department information

### 2. Subject Management
- Add subjects with codes and credits
- Associate subjects with departments

### 3. Room Management
- Add rooms with capacity and type
- Manage lecture halls, labs, and seminar rooms

### 4. Create Timetable
- Select faculty, subject, room, and timeslot
- Try creating conflicting entries to see clash detection

### 5. View Timetable
- Filter by semester and section
- View in grid format
- See all entries in table format

### 6. Analytics Dashboard
- View faculty workload
- Check room utilization statistics

## Testing Clash Detection

### Test 1: Faculty Clash
1. Go to "Create Timetable"
2. Create an entry: Faculty A, Monday 9-10 AM, Room 101
3. Try creating another entry: Same Faculty A, Monday 9-10 AM, Different Room
4. **Expected:** Error message "Faculty Clash"

### Test 2: Room Clash
1. Create an entry: Faculty A, Room 101, Monday 10-11 AM
2. Try creating: Different Faculty B, Same Room 101, Monday 10-11 AM
3. **Expected:** Error message "Room Clash"

### Test 3: Duplicate Subject
1. Create: Subject "DBMS", Sem 3 Section A, Monday 11-12
2. Try creating: Same Subject "DBMS", Sem 3 Section A, Monday 11-12 (different faculty/room)
3. **Expected:** Error message "Duplicate Subject"

## Troubleshooting

### Database Connection Error
- Ensure MariaDB is running: `sudo service mariadb status`
- Check credentials in `/app/timetable_project/backend/config.py`

### CORS Error
- Ensure Flask-CORS is installed
- Check that backend is running on port 5000

### Port Already in Use
- Stop existing Flask instance
- Or change port in `app.py`: `app.run(port=5001)`

## API Endpoints

### Authentication
- POST `/auth/login` - Login
- POST `/auth/logout` - Logout
- GET `/auth/check` - Check authentication

### Faculty
- GET `/faculty/` - Get all faculty
- POST `/faculty/` - Add faculty
- DELETE `/faculty/<id>` - Delete faculty

### Subjects
- GET `/subjects/` - Get all subjects
- POST `/subjects/` - Add subject
- DELETE `/subjects/<id>` - Delete subject

### Rooms
- GET `/rooms/` - Get all rooms
- POST `/rooms/` - Add room
- DELETE `/rooms/<id>` - Delete room

### Timetable
- GET `/timetable/view` - View timetable
- POST `/timetable/` - Create entry (with clash detection)
- GET `/timetable/faculty/<id>` - Get faculty schedule
- GET `/timetable/clashes` - Detect all clashes
- DELETE `/timetable/<id>` - Delete entry

### Analytics
- GET `/timetable/analytics/room-utilization` - Room utilization stats
- GET `/timetable/analytics/faculty-workload` - Faculty workload analysis

## Project Structure

```
timetable_project/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration
│   ├── requirements.txt       # Python dependencies
│   ├── database/
│   │   └── db_config.py       # Database connection utilities
│   └── blueprints/
│       ├── auth.py            # Authentication routes
│       ├── faculty.py         # Faculty CRUD
│       ├── subjects.py        # Subject CRUD
│       ├── rooms.py           # Room CRUD
│       └── timetable.py       # Timetable management
├── frontend/
│   ├── index.html             # Login page
│   ├── dashboard.html         # Main dashboard
│   ├── faculty.html           # Faculty management
│   ├── subjects.html          # Subject management
│   ├── rooms.html             # Room management
│   ├── timetable.html         # Create timetable
│   ├── view_timetable.html    # View timetable
│   ├── css/
│   │   └── style.css          # All styles
│   └── js/
│       └── auth.js            # Authentication logic
└── database/
    ├── schema.sql             # Database schema
    ├── triggers.sql           # Clash detection triggers
    ├── procedures.sql         # Stored procedures
    └── sample_data.sql        # Sample data
```