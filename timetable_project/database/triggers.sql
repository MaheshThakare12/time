-- Triggers for Clash Detection
USE timetable_db;

DELIMITER //

-- Trigger 1: Prevent Faculty Clash
-- A faculty member cannot be assigned to two classes at the same time
CREATE TRIGGER prevent_faculty_clash
BEFORE INSERT ON timetable
FOR EACH ROW
BEGIN
    DECLARE clash_count INT;
    
    SELECT COUNT(*) INTO clash_count
    FROM timetable
    WHERE faculty_id = NEW.faculty_id
    AND timeslot_id = NEW.timeslot_id
    AND academic_year = NEW.academic_year;
    
    IF clash_count > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Faculty Clash: This faculty is already assigned to another class at this time';
    END IF;
END;//

-- Trigger 2: Prevent Room Clash
-- A room cannot be booked for two classes at the same time
CREATE TRIGGER prevent_room_clash
BEFORE INSERT ON timetable
FOR EACH ROW
BEGIN
    DECLARE clash_count INT;
    
    SELECT COUNT(*) INTO clash_count
    FROM timetable
    WHERE room_id = NEW.room_id
    AND timeslot_id = NEW.timeslot_id
    AND academic_year = NEW.academic_year;
    
    IF clash_count > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Room Clash: This room is already booked for another class at this time';
    END IF;
END;//

-- Trigger 3: Prevent Duplicate Subject in Same Slot for Same Section
-- A section cannot have the same subject twice at the same time
CREATE TRIGGER prevent_duplicate_subject
BEFORE INSERT ON timetable
FOR EACH ROW
BEGIN
    DECLARE clash_count INT;
    
    SELECT COUNT(*) INTO clash_count
    FROM timetable
    WHERE subject_id = NEW.subject_id
    AND timeslot_id = NEW.timeslot_id
    AND semester = NEW.semester
    AND section = NEW.section
    AND academic_year = NEW.academic_year;
    
    IF clash_count > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Duplicate Subject: This subject is already scheduled for this section at this time';
    END IF;
END;//

-- Trigger 4: Auto-update faculty_subjects mapping when timetable entry is created
CREATE TRIGGER update_faculty_subject_mapping
AFTER INSERT ON timetable
FOR EACH ROW
BEGIN
    INSERT IGNORE INTO faculty_subjects (faculty_id, subject_id)
    VALUES (NEW.faculty_id, NEW.subject_id);
END;//

DELIMITER ;