# Viva Questions and Answers

## Database Management System (DBMS) Concepts

### 1. What is normalization and why is it important?
**Answer:** Normalization is the process of organizing data in a database to reduce redundancy and improve data integrity. It involves dividing large tables into smaller ones and defining relationships between them. 

In our project:
- **1NF:** All tables have atomic values and primary keys
- **2NF:** No partial dependencies (all non-key attributes depend on entire primary key)
- **3NF:** No transitive dependencies (department info separated from faculty table)

**Importance:**
- Eliminates data redundancy
- Prevents update anomalies
- Ensures data consistency
- Improves query performance

### 2. Explain the triggers used in your project.
**Answer:** We have implemented 4 triggers:

**1. prevent_faculty_clash (BEFORE INSERT)**
- Prevents a faculty member from being assigned to two classes at the same time
- Checks if faculty_id + timeslot_id + academic_year combination already exists
- Raises error with message "Faculty Clash" if duplicate found

**2. prevent_room_clash (BEFORE INSERT)**
- Prevents double-booking of rooms
- Checks if room_id + timeslot_id + academic_year combination exists
- Ensures room availability before scheduling

**3. prevent_duplicate_subject (BEFORE INSERT)**
- Prevents same subject appearing twice for a section at the same time
- Checks subject_id + timeslot_id + semester + section + academic_year
- Maintains logical consistency in timetable

**4. update_faculty_subject_mapping (AFTER INSERT)**
- Automatically updates the many-to-many faculty_subjects table
- Maintains relationship between faculty and subjects they teach

### 3. What are stored procedures and what procedures did you create?
**Answer:** Stored procedures are pre-compiled SQL code blocks stored in the database that can be executed multiple times with different parameters.

**Our Stored Procedures:**

**1. add_timetable_entry**
- Parameters: faculty_id, subject_id, room_id, timeslot_id, semester, section, academic_year
- Inserts new timetable entry with automatic trigger validation

**2. get_timetable_by_section**
- Parameters: semester, section, academic_year
- Returns complete timetable with JOINs across 4 tables
- Ordered by day and time

**3. get_faculty_schedule**
- Parameters: faculty_id, academic_year
- Shows all classes assigned to a faculty member
- Includes workload count using window functions

**4. detect_all_clashes**
- Parameters: academic_year
- Complex query to find all existing clashes
- Uses UNION to combine faculty and room clashes

**5. get_room_utilization**
- Calculates percentage utilization for each room
- Helps in resource planning

**6. get_faculty_workload**
- Shows faculty workload distribution
- Includes subject count and class count per faculty

### 4. Explain the relationships in your database.
**Answer:**

**One-to-Many Relationships:**
- Departments → Faculty (1:N)
- Departments → Subjects (1:N)
- Faculty → Timetable (1:N)
- Subjects → Timetable (1:N)
- Rooms → Timetable (1:N)
- Timeslots → Timetable (1:N)

**Many-to-Many Relationship:**
- Faculty ↔ Subjects (M:N) implemented via faculty_subjects junction table

### 5. What are foreign keys and what is their purpose?
**Answer:** Foreign keys are fields that reference the primary key of another table, establishing relationships between tables.

**In our project:**
- timetable.faculty_id → faculty.id
- timetable.subject_id → subjects.id
- timetable.room_id → rooms.id
- timetable.timeslot_id → timeslots.id
- faculty.department_id → departments.id
- subjects.department_id → departments.id

**Purpose:**
- Maintain referential integrity
- Prevent orphaned records
- Enable CASCADE operations (ON DELETE CASCADE)
- Enforce business rules at database level

### 6. What is the difference between DELETE, TRUNCATE, and DROP?
**Answer:**
- **DELETE:** Removes specific rows based on WHERE clause, can be rolled back, triggers fire, slower
- **TRUNCATE:** Removes all rows, resets AUTO_INCREMENT, faster, minimal logging, cannot be rolled back
- **DROP:** Removes entire table structure and data, cannot be recovered

### 7. Explain ACID properties with examples from your project.
**Answer:**

**Atomicity:** Transaction is all-or-nothing
- Example: When creating timetable entry, all trigger checks must pass or entire insert fails

**Consistency:** Database moves from one valid state to another
- Example: Foreign key constraints ensure referenced faculty, room, subject exist

**Isolation:** Concurrent transactions don't interfere
- Example: Two admins creating timetable entries simultaneously won't cause conflicts

**Durability:** Committed transactions are permanent
- Example: Once timetable entry is saved, it persists even if system crashes

### 8. What indexes did you create and why?
**Answer:** Indexes speed up data retrieval by creating a sorted reference structure.

**Our Indexes:**
- idx_faculty_dept - Fast department-wise faculty lookup
- idx_subject_dept - Quick subject filtering by department
- idx_timetable_faculty - Rapid faculty schedule retrieval
- idx_timetable_room - Room utilization queries
- idx_timetable_timeslot - Time-based filtering
- idx_timetable_section - Section timetable views

### 9. Explain different types of JOINs with examples.
**Answer:**

**INNER JOIN (used in our project):**
```sql
SELECT f.name, s.name, r.room_number, ts.day
FROM timetable t
INNER JOIN faculty f ON t.faculty_id = f.id
INNER JOIN subjects s ON t.subject_id = s.id
INNER JOIN rooms r ON t.room_id = r.id
INNER JOIN timeslots ts ON t.timeslot_id = ts.id;
```
Returns only matching records from both tables.

**LEFT JOIN:**
Would return all faculty even if they have no timetable entries.

**RIGHT JOIN:**
Would return all timetable slots even if no faculty assigned.

**FULL OUTER JOIN:**
Returns all records from both tables with NULLs for non-matches.

### 10. What is the difference between CHAR and VARCHAR?
**Answer:**
- **CHAR(n):** Fixed length, pads with spaces, faster for fixed-size data
- **VARCHAR(n):** Variable length, uses only needed space, better for varying lengths

**In our project:**
- VARCHAR used for names, emails (varying lengths)
- Fixed size not needed as names vary significantly

## Project-Specific Questions

### 11. How does clash detection work in your system?
**Answer:** Three-layer clash detection:

**1. Database Level (Triggers):**
- Automatic validation before INSERT
- Checks faculty, room, and subject conflicts
- Returns specific error messages

**2. Application Level (Flask):**
- Catches database errors
- Returns user-friendly error messages
- HTTP 400 status for conflicts

**3. Frontend Level:**
- Displays error messages to user
- Shows which type of clash occurred
- Prevents form resubmission

### 12. Explain your database schema design decisions.
**Answer:**

**Why separate departments table?**
- Follows 3NF (no transitive dependencies)
- Easier to update department information
- Consistent department data across faculty and subjects

**Why timeslots table?**
- Reusable time configurations
- Easy to modify class timings centrally
- Supports complex scheduling patterns

**Why academic_year field in timetable?**
- Historical data preservation
- Year-wise timetable comparison
- Prevents cross-year conflicts

### 13. How would you handle concurrent timetable creation?
**Answer:**

**Database Level:**
- Transactions with appropriate isolation levels
- Row-level locking during INSERT
- Trigger execution in transaction context

**Application Level:**
- Try-catch error handling
- Retry logic for transient failures
- User notification of conflicts

**Current Implementation:**
- MariaDB default isolation (REPEATABLE READ)
- Triggers execute atomically
- First transaction to commit wins

### 14. What improvements could be made to this system?
**Answer:**

**Database Improvements:**
- Add indexes on commonly filtered columns
- Implement database partitioning for large datasets
- Add audit logs table for tracking changes
- Create views for complex queries

**Feature Improvements:**
- Batch timetable import from CSV/Excel
- Email notifications for faculty schedules
- Mobile responsive design
- Calendar integration
- Conflict resolution suggestions
- Room capacity vs student count validation

**Security Improvements:**
- Password hashing with bcrypt
- Role-based access control
- SQL injection prevention (already using parameterized queries)
- Rate limiting on API endpoints

### 15. Explain the Blueprint architecture in Flask.
**Answer:** Blueprints organize Flask applications into modular components.

**Our Blueprints:**
- **auth:** Authentication and session management
- **faculty:** Faculty CRUD operations
- **subjects:** Subject management
- **rooms:** Room management
- **timetable:** Timetable creation and viewing

**Benefits:**
- Code organization and maintainability
- Reusability across projects
- Clear separation of concerns
- Independent testing of modules
- Scalability for large applications

## SQL Query Questions

### 16. Write a query to find faculty teaching the most classes.
```sql
SELECT f.name, COUNT(t.id) as class_count
FROM faculty f
LEFT JOIN timetable t ON f.id = t.faculty_id
GROUP BY f.id
ORDER BY class_count DESC
LIMIT 1;
```

### 17. Write a query to find unutilized rooms.
```sql
SELECT r.room_number, r.building
FROM rooms r
LEFT JOIN timetable t ON r.id = t.room_id
WHERE t.id IS NULL;
```

### 18. Write a query to find free time slots for a faculty.
```sql
SELECT ts.day, ts.start_time, ts.end_time
FROM timeslots ts
WHERE ts.id NOT IN (
    SELECT timeslot_id 
    FROM timetable 
    WHERE faculty_id = 1 AND academic_year = '2024-25'
)
ORDER BY FIELD(ts.day, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'), 
         ts.start_time;
```

### 19. Find subjects taught by multiple faculty.
```sql
SELECT s.name, COUNT(DISTINCT fs.faculty_id) as faculty_count
FROM subjects s
INNER JOIN faculty_subjects fs ON s.id = fs.subject_id
GROUP BY s.id
HAVING faculty_count > 1;
```

### 20. Get complete schedule for a specific day and semester.
```sql
SELECT 
    ts.start_time,
    ts.end_time,
    s.name as subject,
    f.name as faculty,
    r.room_number,
    t.section
FROM timetable t
INNER JOIN timeslots ts ON t.timeslot_id = ts.id
INNER JOIN subjects s ON t.subject_id = s.id
INNER JOIN faculty f ON t.faculty_id = f.id
INNER JOIN rooms r ON t.room_id = r.id
WHERE ts.day = 'Monday' 
  AND t.semester = 3
  AND t.academic_year = '2024-25'
ORDER BY t.section, ts.start_time;
```

## General Questions

### 21. What is the difference between primary key and unique key?
**Answer:**
- **Primary Key:** Uniquely identifies each record, cannot be NULL, only one per table
- **Unique Key:** Ensures uniqueness, can have NULL values, multiple allowed per table

### 22. What are constraints in SQL?
**Answer:** Rules enforced on data columns:
- **NOT NULL:** Column cannot have NULL values
- **UNIQUE:** All values must be different
- **PRIMARY KEY:** Combination of NOT NULL and UNIQUE
- **FOREIGN KEY:** Links to another table's primary key
- **CHECK:** Values must satisfy a condition
- **DEFAULT:** Sets default value if none provided

### 23. Explain transaction management.
**Answer:** Transactions are sequences of database operations treated as a single unit.

**Commands:**
- **BEGIN/START TRANSACTION:** Start transaction
- **COMMIT:** Save changes permanently
- **ROLLBACK:** Undo changes
- **SAVEPOINT:** Create checkpoint within transaction

### 24. What is the difference between WHERE and HAVING?
**Answer:**
- **WHERE:** Filters rows before grouping, cannot use aggregate functions
- **HAVING:** Filters groups after GROUP BY, can use aggregate functions

```sql
-- WHERE example
SELECT * FROM faculty WHERE department_id = 1;

-- HAVING example
SELECT department_id, COUNT(*) 
FROM faculty 
GROUP BY department_id 
HAVING COUNT(*) > 5;
```

### 25. What security measures did you implement?
**Answer:**

**Database Level:**
- User authentication (users table)
- Password storage (would use hashing in production)
- Parameterized queries (prevents SQL injection)

**Application Level:**
- Session-based authentication
- Login required decorator for protected routes
- CORS configuration for frontend access
- Error handling to prevent information leakage

**Recommended Additions:**
- Bcrypt password hashing
- JWT tokens for API authentication
- Rate limiting
- Input validation and sanitization
- HTTPS in production
