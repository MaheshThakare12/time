# Entity-Relationship (ER) Diagram

## Entities and Attributes

### 1. USERS
- **Primary Key:** id
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - username (VARCHAR(50), UNIQUE, NOT NULL)
  - password_hash (VARCHAR(255), NOT NULL)
  - role (ENUM: 'admin', 'staff')
  - created_at (TIMESTAMP)

### 2. DEPARTMENTS
- **Primary Key:** id
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - name (VARCHAR(100), UNIQUE, NOT NULL)
  - code (VARCHAR(10), UNIQUE, NOT NULL)
  - created_at (TIMESTAMP)

### 3. FACULTY
- **Primary Key:** id
- **Foreign Key:** department_id → DEPARTMENTS(id)
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - name (VARCHAR(100), NOT NULL)
  - email (VARCHAR(100), UNIQUE, NOT NULL)
  - phone (VARCHAR(15))
  - department_id (INT, NOT NULL)
  - created_at (TIMESTAMP)

### 4. SUBJECTS
- **Primary Key:** id
- **Foreign Key:** department_id → DEPARTMENTS(id)
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - name (VARCHAR(100), NOT NULL)
  - code (VARCHAR(10), UNIQUE, NOT NULL)
  - credits (INT, DEFAULT 3)
  - department_id (INT, NOT NULL)
  - created_at (TIMESTAMP)

### 5. ROOMS
- **Primary Key:** id
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - room_number (VARCHAR(20), UNIQUE, NOT NULL)
  - capacity (INT, NOT NULL)
  - building (VARCHAR(50))
  - room_type (ENUM: 'Lecture Hall', 'Lab', 'Seminar Room', 'Tutorial Room')
  - created_at (TIMESTAMP)

### 6. TIMESLOTS
- **Primary Key:** id
- **Unique Constraint:** (day, start_time, end_time)
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - day (ENUM: 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
  - start_time (TIME, NOT NULL)
  - end_time (TIME, NOT NULL)
  - slot_name (VARCHAR(50), NOT NULL)
  - created_at (TIMESTAMP)

### 7. TIMETABLE (Main Entity)
- **Primary Key:** id
- **Foreign Keys:**
  - faculty_id → FACULTY(id)
  - subject_id → SUBJECTS(id)
  - room_id → ROOMS(id)
  - timeslot_id → TIMESLOTS(id)
- **Attributes:**
  - id (INT, AUTO_INCREMENT)
  - faculty_id (INT, NOT NULL)
  - subject_id (INT, NOT NULL)
  - room_id (INT, NOT NULL)
  - timeslot_id (INT, NOT NULL)
  - semester (INT, NOT NULL)
  - section (VARCHAR(10), NOT NULL)
  - academic_year (VARCHAR(20), NOT NULL)
  - created_at (TIMESTAMP)

### 8. FACULTY_SUBJECTS (Junction Table)
- **Composite Primary Key:** (faculty_id, subject_id)
- **Foreign Keys:**
  - faculty_id → FACULTY(id)
  - subject_id → SUBJECTS(id)

## Relationships

### 1. DEPARTMENTS ↔ FACULTY
- **Type:** One-to-Many
- **Relationship:** One department has many faculty members
- **Cardinality:** 1:N
- **Participation:** Total (every faculty must belong to a department)

### 2. DEPARTMENTS ↔ SUBJECTS
- **Type:** One-to-Many
- **Relationship:** One department offers many subjects
- **Cardinality:** 1:N
- **Participation:** Total (every subject belongs to a department)

### 3. FACULTY ↔ SUBJECTS
- **Type:** Many-to-Many
- **Relationship:** A faculty can teach multiple subjects, a subject can be taught by multiple faculty
- **Implemented via:** FACULTY_SUBJECTS junction table
- **Cardinality:** M:N

### 4. TIMETABLE ↔ FACULTY
- **Type:** Many-to-One
- **Relationship:** Many timetable entries can have the same faculty
- **Cardinality:** N:1
- **Constraint:** Triggers prevent faculty from being in two places at once

### 5. TIMETABLE ↔ SUBJECTS
- **Type:** Many-to-One
- **Relationship:** Many timetable entries can have the same subject
- **Cardinality:** N:1

### 6. TIMETABLE ↔ ROOMS
- **Type:** Many-to-One
- **Relationship:** Many timetable entries can use the same room (at different times)
- **Cardinality:** N:1
- **Constraint:** Triggers prevent room double-booking

### 7. TIMETABLE ↔ TIMESLOTS
- **Type:** Many-to-One
- **Relationship:** Many timetable entries can use the same timeslot (for different sections)
- **Cardinality:** N:1

## Normalization

### First Normal Form (1NF)
✅ All attributes contain atomic values
✅ No repeating groups
✅ Each table has a primary key

### Second Normal Form (2NF)
✅ All non-key attributes are fully functionally dependent on the primary key
✅ No partial dependencies

### Third Normal Form (3NF)
✅ No transitive dependencies
✅ All non-key attributes depend only on the primary key

**Example of 3NF Achievement:**
- Department information is separated into DEPARTMENTS table
- Instead of storing department_name in FACULTY table, we store department_id (foreign key)
- This eliminates redundancy and update anomalies

## Key Constraints

### Primary Key Constraints
- Every table has a unique identifier (id)
- Auto-incremented for data integrity

### Foreign Key Constraints
- ON DELETE CASCADE: Deleting a department deletes associated faculty and subjects
- Maintains referential integrity

### Unique Constraints
- faculty.email - No duplicate emails
- subjects.code - Unique subject codes
- rooms.room_number - Unique room identifiers
- timeslots (day, start_time, end_time) - No duplicate time slots

### Check Constraints (via ENUM)
- timeslots.day - Only valid weekdays
- rooms.room_type - Only predefined room types

## Triggers for Business Logic

### 1. prevent_faculty_clash
- **Purpose:** Ensure a faculty member isn't scheduled for two classes simultaneously
- **Trigger Type:** BEFORE INSERT
- **Table:** timetable

### 2. prevent_room_clash
- **Purpose:** Ensure a room isn't double-booked
- **Trigger Type:** BEFORE INSERT
- **Table:** timetable

### 3. prevent_duplicate_subject
- **Purpose:** Prevent same subject appearing twice for a section at the same time
- **Trigger Type:** BEFORE INSERT
- **Table:** timetable

### 4. update_faculty_subject_mapping
- **Purpose:** Automatically update many-to-many relationship
- **Trigger Type:** AFTER INSERT
- **Table:** timetable

## Indexes

### Performance Optimization
- idx_faculty_dept - Fast lookup of faculty by department
- idx_subject_dept - Fast lookup of subjects by department
- idx_timetable_faculty - Quick faculty schedule retrieval
- idx_timetable_room - Room utilization analysis
- idx_timetable_timeslot - Timeslot-based queries
- idx_timetable_section - Section timetable filtering

## Visual ER Diagram (Text Representation)

```
┌─────────────┐
│ DEPARTMENTS │
├─────────────┤
│ PK: id      │
│    name     │
│    code     │
└──────┬──────┘
       │
       │ 1:N
       ├───────────────────────┐
       │                       │
       ↓                       ↓
┌─────────────┐         ┌─────────────┐
│   FACULTY   │         │  SUBJECTS   │
├─────────────┤         ├─────────────┤
│ PK: id      │ M:N     │ PK: id      │
│    name     │←───────→│    name     │
│    email    │         │    code     │
│ FK: dept_id │         │    credits  │
└──────┬──────┘         │ FK: dept_id │
       │                └──────┬──────┘
       │                       │
       │                       │
       │  ┌──────────────────┐ │
       │  │   TIMETABLE      │ │
       └─→│ PK: id           │←┘
          │ FK: faculty_id   │
          │ FK: subject_id   │←┐
          │ FK: room_id      │ │
          │ FK: timeslot_id  │ │
          │    semester      │ │
          │    section       │ │
          └────┬────────┬────┘ │
               │        │      │
               ↓        ↓      │
        ┌───────────┐ ┌──────────┐
        │   ROOMS   │ │TIMESLOTS │
        ├───────────┤ ├──────────┤
        │ PK: id    │ │ PK: id   │
        │ room_no   │ │ day      │
        │ capacity  │ │ start    │
        │ type      │ │ end      │
        └───────────┘ └──────────┘
```