# Timetable Clash Detector - Complete DBMS Project

A production-quality college timetable management system with automatic clash detection using MySQL, Flask, and Vanilla JavaScript.

## 🎯 Project Overview

This system manages college timetables while automatically detecting and preventing scheduling conflicts between:
- **Faculty** (no double-booking of professors)
- **Rooms** (no overlapping room assignments)
- **Subjects** (no duplicate subjects for same section/time)

## 🛠️ Tech Stack

### Backend
- **Language:** Python 3.8+
- **Framework:** Flask 3.0 with Blueprint architecture
- **Database:** MySQL/MariaDB 10.11+
- **ORM:** Native MariaDB connector

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients
- **Vanilla JavaScript** - No frameworks, pure ES6+

### Database Features
- ✅ Normalized to 3NF
- ✅ 4 Triggers for clash prevention
- ✅ 6 Stored procedures
- ✅ Complex JOIN queries
- ✅ Indexes for performance
- ✅ Foreign key constraints

## 📊 Database Schema

### Tables (8 total)

1. **users** - Admin authentication
2. **departments** - Academic departments (CSE, ECE, etc.)
3. **faculty** - Faculty members
4. **subjects** - Courses/subjects
5. **rooms** - Lecture halls, labs, seminar rooms
6. **timeslots** - Time periods (day + start/end time)
7. **timetable** - Main scheduling table
8. **faculty_subjects** - Many-to-many relationship

## 🚀 Quick Start

### 1. Database Setup

```bash
# Start MySQL/MariaDB
sudo service mariadb start

# Import database
cd /app/timetable_project/database
mariadb -u root < schema.sql
mariadb -u root < triggers.sql
mariadb -u root < procedures.sql
mariadb -u root < sample_data.sql

# Verify
mariadb -u root timetable_db -e "SHOW TABLES;"
```

### 2. Backend Setup

```bash
cd /app/timetable_project/backend

# Install dependencies
pip install -r requirements.txt

# Run server
python app.py
```

Server runs on: `http://localhost:5000`

### 3. Frontend Access

**Option A: Direct file access**
```bash
# Open in browser
/app/timetable_project/frontend/index.html
```

**Option B: HTTP server**
```bash
cd /app/timetable_project/frontend
python -m http.server 8080
```

### 4. Login Credentials

```
Username: admin
Password: admin123
```

## 📁 Project Structure

```
timetable_project/
├── backend/
│   ├── app.py                      # Flask main app
│   ├── config.py                   # Configuration
│   ├── requirements.txt            # Dependencies
│   ├── database/
│   │   └── db_config.py           # DB utilities
│   └── blueprints/
│       ├── auth.py                # Authentication
│       ├── faculty.py             # Faculty CRUD
│       ├── subjects.py            # Subject CRUD
│       ├── rooms.py               # Room CRUD
│       └── timetable.py           # Timetable management
│
├── frontend/
│   ├── index.html                 # Login page
│   ├── dashboard.html             # Main dashboard
│   ├── faculty.html               # Faculty management
│   ├── subjects.html              # Subject management
│   ├── rooms.html                 # Room management
│   ├── timetable.html             # Create timetable
│   ├── view_timetable.html        # View timetable
│   ├── css/
│   │   └── style.css             # All styles
│   └── js/
│       └── auth.js               # Auth logic
│
├── database/
│   ├── schema.sql                 # Database structure
│   ├── triggers.sql               # Clash detection
│   ├── procedures.sql             # Stored procedures
│   └── sample_data.sql            # Sample data
│
└── docs/
    ├── HOW_TO_RUN.md             # Setup guide
    ├── ER_DIAGRAM.md             # ER diagram
    └── VIVA_QUESTIONS.md         # Viva prep
```

## ⚡ Key Features

### 1. Clash Detection (Database Triggers)

#### Faculty Clash Prevention
```sql
-- Prevents faculty double-booking
CREATE TRIGGER prevent_faculty_clash
BEFORE INSERT ON timetable
-- Checks if faculty is already assigned at that time
```

#### Room Clash Prevention
```sql
-- Prevents room double-booking
CREATE TRIGGER prevent_room_clash
BEFORE INSERT ON timetable
-- Ensures room availability
```

#### Duplicate Subject Prevention
```sql
-- Prevents same subject twice for a section
CREATE TRIGGER prevent_duplicate_subject
BEFORE INSERT ON timetable
-- Maintains logical consistency
```

### 2. Stored Procedures

1. **add_timetable_entry** - Insert with validation
2. **get_timetable_by_section** - Fetch section timetable
3. **get_faculty_schedule** - Faculty's complete schedule
4. **detect_all_clashes** - Find all conflicts
5. **get_room_utilization** - Room usage statistics
6. **get_faculty_workload** - Faculty workload analysis

### 3. Complex SQL Queries

- **4-table JOINs** for complete timetable view
- **GROUP BY** for analytics
- **Subqueries** for conflict detection
- **Window functions** for workload calculation
- **UNION** for combining clash types

## 🧪 Testing Clash Detection

### Test 1: Faculty Clash
1. Create entry: Faculty A, Monday 9-10, Room 101
2. Try: Same Faculty A, Monday 9-10, Room 102
3. **Result:** ❌ Error "Faculty Clash"

### Test 2: Room Clash
1. Create entry: Faculty A, Room 101, Monday 10-11
2. Try: Faculty B, Room 101, Monday 10-11
3. **Result:** ❌ Error "Room Clash"

### Test 3: Duplicate Subject
1. Create: DBMS, Sem 3-A, Monday 11-12
2. Try: DBMS, Sem 3-A, Monday 11-12 (different faculty/room)
3. **Result:** ❌ Error "Duplicate Subject"

## 🔌 API Endpoints

### Authentication
```
POST   /auth/login       - User login
POST   /auth/logout      - User logout
GET    /auth/check       - Check auth status
```

### Faculty Management
```
GET    /faculty/         - Get all faculty
GET    /faculty/<id>     - Get single faculty
POST   /faculty/         - Add faculty
PUT    /faculty/<id>     - Update faculty
DELETE /faculty/<id>     - Delete faculty
```

### Subject Management
```
GET    /subjects/        - Get all subjects
GET    /subjects/<id>    - Get single subject
POST   /subjects/        - Add subject
PUT    /subjects/<id>    - Update subject
DELETE /subjects/<id>    - Delete subject
```

### Room Management
```
GET    /rooms/           - Get all rooms
GET    /rooms/<id>       - Get single room
POST   /rooms/           - Add room
PUT    /rooms/<id>       - Update room
DELETE /rooms/<id>       - Delete room
```

### Timetable Management
```
GET    /timetable/view                          - View timetable
POST   /timetable/                              - Create entry (with clash detection)
GET    /timetable/faculty/<id>                  - Faculty schedule
GET    /timetable/clashes                       - Detect all clashes
GET    /timetable/analytics/room-utilization    - Room stats
GET    /timetable/analytics/faculty-workload    - Faculty workload
DELETE /timetable/<id>                          - Delete entry
```

## 📚 DBMS Concepts Demonstrated

### Normalization
- **1NF:** Atomic values, primary keys
- **2NF:** No partial dependencies
- **3NF:** No transitive dependencies

### Constraints
- PRIMARY KEY (unique identifiers)
- FOREIGN KEY (referential integrity)
- UNIQUE (email, codes)
- NOT NULL (mandatory fields)
- CHECK via ENUM (valid days, room types)

### Triggers
- BEFORE INSERT validation
- AFTER INSERT automation
- Error handling with SIGNAL

### Stored Procedures
- Parameterized operations
- Complex business logic
- Reusable database functions

### Joins
- INNER JOIN (timetable view)
- LEFT JOIN (analytics)
- Multiple table joins (4+ tables)

### Indexes
- Primary key indexes
- Foreign key indexes
- Custom performance indexes

## 🎓 Viva Preparation

### Key Topics to Study

1. **Normalization:** Why separate departments? (3NF)
2. **Triggers:** How clash detection works
3. **Stored Procedures:** Benefits over regular queries
4. **Foreign Keys:** Referential integrity
5. **ACID Properties:** Transaction guarantees
6. **JOIN Types:** INNER vs LEFT vs RIGHT
7. **Indexes:** Performance optimization
8. **Blueprint Architecture:** Flask modularity

### Sample Questions

**Q: Why use triggers instead of application logic?**
A: Database-level enforcement ensures data integrity regardless of which application accesses the database. Triggers are atomic, automatic, and cannot be bypassed.

**Q: Explain your normalization.**
A: Department info separated from faculty (3NF). No redundancy - department name stored once in departments table, referenced by ID in faculty table.

**Q: What if two admins create conflicting entries simultaneously?**
A: Database transactions with isolation ensure triggers execute atomically. First successful commit wins, second gets clash error.

## 📈 Sample Data Included

- 5 Departments (CSE, ECE, ME, CE, IT)
- 10 Faculty members
- 14 Subjects
- 12 Rooms
- 30 Timeslots (5 days × 6 periods)
- 16+ Timetable entries

## 🔒 Security Features

- Session-based authentication
- Parameterized queries (SQL injection prevention)
- Password authentication (admin login)
- CORS configuration
- Error handling

## 🎨 Frontend Features

- **Responsive design** - Works on mobile/desktop
- **Modern UI** - Gradient backgrounds, card layouts
- **Real-time feedback** - Success/error messages
- **Grid timetable view** - Visual schedule display
- **Analytics dashboard** - Faculty workload, room utilization
- **Form validation** - Client-side checks

## 🚦 Common Issues & Solutions

### Database Connection Error
```bash
# Check if MariaDB is running
sudo service mariadb status

# Restart if needed
sudo service mariadb restart
```

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>
```

### CORS Error
```bash
# Ensure Flask-CORS is installed
pip install Flask-Cors

# Check CORS configuration in app.py
```

## 📝 Future Enhancements

### Database
- Audit logs table (track all changes)
- Student table for capacity validation
- Prerequisites table for subject dependencies
- Academic calendar table

### Features
- CSV/Excel import for batch entry
- Email notifications for faculty
- Mobile app integration
- Calendar export (iCal format)
- Conflict resolution suggestions
- Room capacity validation

### Security
- bcrypt password hashing
- JWT token authentication
- Role-based access control
- Rate limiting
- Input sanitization

## 👥 Contributors

**Your Name** - Database design, backend development, frontend implementation

## 📄 License

Educational project for DBMS course

## 📞 Support

For viva questions or doubts:
- Review `/docs/VIVA_QUESTIONS.md`
- Check `/docs/ER_DIAGRAM.md`
- Read `/docs/HOW_TO_RUN.md`

## ✅ Checklist for Submission

- [x] Normalized database (3NF)
- [x] 8 tables with relationships
- [x] 4 triggers for clash detection
- [x] 6 stored procedures
- [x] Complex JOIN queries
- [x] Foreign key constraints
- [x] Indexes for performance
- [x] Flask Blueprint architecture
- [x] RESTful API
- [x] Vanilla JS frontend
- [x] Sample data
- [x] ER diagram documentation
- [x] Viva Q&A preparation
- [x] HOW_TO_RUN guide

---

**Project Status:** ✅ Complete & Ready for Demo

**Last Updated:** January 2026
