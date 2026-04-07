-- Stored Procedures for Timetable Management
USE timetable_db;

DELIMITER //

-- Procedure 1: Add Timetable Entry with Validation
CREATE PROCEDURE add_timetable_entry(
    IN p_faculty_id INT,
    IN p_subject_id INT,
    IN p_room_id INT,
    IN p_timeslot_id INT,
    IN p_semester INT,
    IN p_section VARCHAR(10),
    IN p_academic_year VARCHAR(20)
)
BEGIN
    -- All validations are handled by triggers
    INSERT INTO timetable (faculty_id, subject_id, room_id, timeslot_id, semester, section, academic_year)
    VALUES (p_faculty_id, p_subject_id, p_room_id, p_timeslot_id, p_semester, p_section, p_academic_year);
    
    SELECT 'Timetable entry added successfully' AS message, LAST_INSERT_ID() AS timetable_id;
END;//

-- Procedure 2: Get Complete Timetable by Section
CREATE PROCEDURE get_timetable_by_section(
    IN p_semester INT,
    IN p_section VARCHAR(10),
    IN p_academic_year VARCHAR(20)
)
BEGIN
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
        t.section
    FROM timetable t
    INNER JOIN faculty f ON t.faculty_id = f.id
    INNER JOIN subjects s ON t.subject_id = s.id
    INNER JOIN rooms r ON t.room_id = r.id
    INNER JOIN timeslots ts ON t.timeslot_id = ts.id
    WHERE t.semester = p_semester
    AND t.section = p_section
    AND t.academic_year = p_academic_year
    ORDER BY 
        FIELD(ts.day, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'),
        ts.start_time;
END;//

-- Procedure 3: Get Faculty Schedule
CREATE PROCEDURE get_faculty_schedule(
    IN p_faculty_id INT,
    IN p_academic_year VARCHAR(20)
)
BEGIN
    SELECT 
        f.name AS faculty_name,
        s.name AS subject_name,
        r.room_number,
        ts.day,
        ts.start_time,
        ts.end_time,
        ts.slot_name,
        t.semester,
        t.section,
        COUNT(*) OVER() AS total_classes
    FROM timetable t
    INNER JOIN faculty f ON t.faculty_id = f.id
    INNER JOIN subjects s ON t.subject_id = s.id
    INNER JOIN rooms r ON t.room_id = r.id
    INNER JOIN timeslots ts ON t.timeslot_id = ts.id
    WHERE t.faculty_id = p_faculty_id
    AND t.academic_year = p_academic_year
    ORDER BY 
        FIELD(ts.day, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'),
        ts.start_time;
END;//

-- Procedure 4: Detect All Clashes (Complex Query)
CREATE PROCEDURE detect_all_clashes(
    IN p_academic_year VARCHAR(20)
)
BEGIN
    -- Faculty clashes
    SELECT 
        'Faculty Clash' AS clash_type,
        f.name AS faculty_name,
        ts.day,
        ts.start_time,
        ts.end_time,
        GROUP_CONCAT(CONCAT(t.semester, '-', t.section, ' (', s.name, ')') SEPARATOR ', ') AS conflicting_classes
    FROM timetable t1
    INNER JOIN timetable t2 ON t1.faculty_id = t2.faculty_id 
        AND t1.timeslot_id = t2.timeslot_id 
        AND t1.id < t2.id
        AND t1.academic_year = t2.academic_year
    INNER JOIN faculty f ON t1.faculty_id = f.id
    INNER JOIN timeslots ts ON t1.timeslot_id = ts.id
    INNER JOIN timetable t ON t.faculty_id = f.id AND t.timeslot_id = ts.id AND t.academic_year = p_academic_year
    INNER JOIN subjects s ON t.subject_id = s.id
    WHERE t1.academic_year = p_academic_year
    GROUP BY f.id, ts.id
    
    UNION ALL
    
    -- Room clashes
    SELECT 
        'Room Clash' AS clash_type,
        r.room_number AS faculty_name,
        ts.day,
        ts.start_time,
        ts.end_time,
        GROUP_CONCAT(CONCAT(t.semester, '-', t.section, ' (', s.name, ')') SEPARATOR ', ') AS conflicting_classes
    FROM timetable t1
    INNER JOIN timetable t2 ON t1.room_id = t2.room_id 
        AND t1.timeslot_id = t2.timeslot_id 
        AND t1.id < t2.id
        AND t1.academic_year = t2.academic_year
    INNER JOIN rooms r ON t1.room_id = r.id
    INNER JOIN timeslots ts ON t1.timeslot_id = ts.id
    INNER JOIN timetable t ON t.room_id = r.id AND t.timeslot_id = ts.id AND t.academic_year = p_academic_year
    INNER JOIN subjects s ON t.subject_id = s.id
    WHERE t1.academic_year = p_academic_year
    GROUP BY r.id, ts.id;
END;//

-- Procedure 5: Get Room Utilization Statistics
CREATE PROCEDURE get_room_utilization(
    IN p_academic_year VARCHAR(20)
)
BEGIN
    SELECT 
        r.room_number,
        r.building,
        r.capacity,
        COUNT(t.id) AS classes_scheduled,
        ROUND((COUNT(t.id) * 100.0 / (SELECT COUNT(*) FROM timeslots)), 2) AS utilization_percentage
    FROM rooms r
    LEFT JOIN timetable t ON r.id = t.room_id AND t.academic_year = p_academic_year
    GROUP BY r.id
    ORDER BY utilization_percentage DESC;
END;//

-- Procedure 6: Get Faculty Workload Analysis
CREATE PROCEDURE get_faculty_workload(
    IN p_academic_year VARCHAR(20)
)
BEGIN
    SELECT 
        f.name AS faculty_name,
        d.name AS department,
        COUNT(DISTINCT t.subject_id) AS subjects_taught,
        COUNT(t.id) AS total_classes,
        GROUP_CONCAT(DISTINCT s.name SEPARATOR ', ') AS subject_list
    FROM faculty f
    LEFT JOIN timetable t ON f.id = t.faculty_id AND t.academic_year = p_academic_year
    LEFT JOIN subjects s ON t.subject_id = s.id
    INNER JOIN departments d ON f.department_id = d.id
    GROUP BY f.id
    ORDER BY total_classes DESC;
END;//

DELIMITER ;