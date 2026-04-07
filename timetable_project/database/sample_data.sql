-- Sample Data for Timetable Clash Detector
USE timetable_db;

-- Insert Admin User (password: admin123)
INSERT INTO users (username, password_hash, role) VALUES
('admin', 'scrypt:32768:8:1$C8b3k5L9m1n2o4p6$a8f7e6d5c4b3a2918273645f5e4d3c2b1a0f9e8d7c6b5a4938271615f4e3d2c1b0a9f8e7d6c5b4a3928170605f4e3d2c1b', 'admin');

-- Insert Departments
INSERT INTO departments (name, code) VALUES
('Computer Science', 'CSE'),
('Electronics & Communication', 'ECE'),
('Mechanical Engineering', 'ME'),
('Civil Engineering', 'CE'),
('Information Technology', 'IT');

-- Insert Faculty
INSERT INTO faculty (name, email, phone, department_id) VALUES
('Dr. Rajesh Kumar', 'rajesh.kumar@college.edu', '9876543210', 1),
('Prof. Anita Sharma', 'anita.sharma@college.edu', '9876543211', 1),
('Dr. Vikram Singh', 'vikram.singh@college.edu', '9876543212', 2),
('Prof. Meera Patel', 'meera.patel@college.edu', '9876543213', 2),
('Dr. Suresh Reddy', 'suresh.reddy@college.edu', '9876543214', 3),
('Prof. Kavita Desai', 'kavita.desai@college.edu', '9876543215', 4),
('Dr. Amit Verma', 'amit.verma@college.edu', '9876543216', 1),
('Prof. Priya Nair', 'priya.nair@college.edu', '9876543217', 5),
('Dr. Ramesh Gupta', 'ramesh.gupta@college.edu', '9876543218', 1),
('Prof. Deepa Menon', 'deepa.menon@college.edu', '9876543219', 2);

-- Insert Subjects
INSERT INTO subjects (name, code, credits, department_id) VALUES
('Data Structures', 'CS201', 4, 1),
('Database Management Systems', 'CS301', 4, 1),
('Operating Systems', 'CS302', 4, 1),
('Computer Networks', 'CS303', 4, 1),
('Web Technologies', 'CS304', 3, 1),
('Digital Electronics', 'EC201', 4, 2),
('Microprocessors', 'EC301', 4, 2),
('Signal Processing', 'EC302', 4, 2),
('Thermodynamics', 'ME201', 4, 3),
('Fluid Mechanics', 'ME301', 4, 3),
('Structural Analysis', 'CE301', 4, 4),
('Software Engineering', 'IT301', 4, 5),
('Machine Learning', 'CS401', 4, 1),
('Cloud Computing', 'IT401', 3, 5);

-- Insert Rooms
INSERT INTO rooms (room_number, capacity, building, room_type) VALUES
('A-101', 60, 'A Block', 'Lecture Hall'),
('A-102', 60, 'A Block', 'Lecture Hall'),
('A-103', 60, 'A Block', 'Lecture Hall'),
('B-201', 40, 'B Block', 'Tutorial Room'),
('B-202', 40, 'B Block', 'Tutorial Room'),
('C-301', 80, 'C Block', 'Lecture Hall'),
('C-302', 80, 'C Block', 'Lecture Hall'),
('LAB-1', 30, 'D Block', 'Lab'),
('LAB-2', 30, 'D Block', 'Lab'),
('LAB-3', 30, 'D Block', 'Lab'),
('SEM-1', 25, 'A Block', 'Seminar Room'),
('SEM-2', 25, 'B Block', 'Seminar Room');

-- Insert Timeslots
INSERT INTO timeslots (day, start_time, end_time, slot_name) VALUES
('Monday', '09:00:00', '10:00:00', 'Period 1'),
('Monday', '10:00:00', '11:00:00', 'Period 2'),
('Monday', '11:15:00', '12:15:00', 'Period 3'),
('Monday', '12:15:00', '13:15:00', 'Period 4'),
('Monday', '14:00:00', '15:00:00', 'Period 5'),
('Monday', '15:00:00', '16:00:00', 'Period 6'),

('Tuesday', '09:00:00', '10:00:00', 'Period 1'),
('Tuesday', '10:00:00', '11:00:00', 'Period 2'),
('Tuesday', '11:15:00', '12:15:00', 'Period 3'),
('Tuesday', '12:15:00', '13:15:00', 'Period 4'),
('Tuesday', '14:00:00', '15:00:00', 'Period 5'),
('Tuesday', '15:00:00', '16:00:00', 'Period 6'),

('Wednesday', '09:00:00', '10:00:00', 'Period 1'),
('Wednesday', '10:00:00', '11:00:00', 'Period 2'),
('Wednesday', '11:15:00', '12:15:00', 'Period 3'),
('Wednesday', '12:15:00', '13:15:00', 'Period 4'),
('Wednesday', '14:00:00', '15:00:00', 'Period 5'),
('Wednesday', '15:00:00', '16:00:00', 'Period 6'),

('Thursday', '09:00:00', '10:00:00', 'Period 1'),
('Thursday', '10:00:00', '11:00:00', 'Period 2'),
('Thursday', '11:15:00', '12:15:00', 'Period 3'),
('Thursday', '12:15:00', '13:15:00', 'Period 4'),
('Thursday', '14:00:00', '15:00:00', 'Period 5'),
('Thursday', '15:00:00', '16:00:00', 'Period 6'),

('Friday', '09:00:00', '10:00:00', 'Period 1'),
('Friday', '10:00:00', '11:00:00', 'Period 2'),
('Friday', '11:15:00', '12:15:00', 'Period 3'),
('Friday', '12:15:00', '13:15:00', 'Period 4'),
('Friday', '14:00:00', '15:00:00', 'Period 5'),
('Friday', '15:00:00', '16:00:00', 'Period 6');

-- Insert Sample Timetable Entries (Semester 3, Section A, Academic Year 2024-25)
INSERT INTO timetable (faculty_id, subject_id, room_id, timeslot_id, semester, section, academic_year) VALUES
-- Monday
(1, 1, 1, 1, 3, 'A', '2024-25'),  -- Dr. Rajesh Kumar, Data Structures, A-101, Monday 9-10
(2, 2, 2, 2, 3, 'A', '2024-25'),  -- Prof. Anita Sharma, DBMS, A-102, Monday 10-11
(7, 3, 1, 3, 3, 'A', '2024-25'),  -- Dr. Amit Verma, Operating Systems, A-101, Monday 11:15-12:15
(9, 4, 1, 4, 3, 'A', '2024-25'),  -- Dr. Ramesh Gupta, Computer Networks, A-101, Monday 12:15-13:15

-- Tuesday
(2, 2, 1, 7, 3, 'A', '2024-25'),  -- Prof. Anita Sharma, DBMS, A-101, Tuesday 9-10
(1, 1, 2, 8, 3, 'A', '2024-25'),  -- Dr. Rajesh Kumar, Data Structures, A-102, Tuesday 10-11
(7, 5, 1, 9, 3, 'A', '2024-25'),  -- Dr. Amit Verma, Web Technologies, A-101, Tuesday 11:15-12:15

-- Wednesday
(9, 4, 1, 13, 3, 'A', '2024-25'), -- Dr. Ramesh Gupta, Computer Networks, A-101, Wednesday 9-10
(7, 3, 1, 14, 3, 'A', '2024-25'), -- Dr. Amit Verma, Operating Systems, A-101, Wednesday 10-11
(1, 1, 8, 15, 3, 'A', '2024-25'), -- Dr. Rajesh Kumar, Data Structures Lab, LAB-1, Wednesday 11:15-12:15

-- Thursday
(2, 2, 1, 19, 3, 'A', '2024-25'), -- Prof. Anita Sharma, DBMS, A-101, Thursday 9-10
(9, 4, 1, 20, 3, 'A', '2024-25'), -- Dr. Ramesh Gupta, Computer Networks, A-101, Thursday 10-11
(7, 5, 1, 21, 3, 'A', '2024-25'), -- Dr. Amit Verma, Web Technologies, A-101, Thursday 11:15-12:15

-- Friday
(1, 1, 1, 25, 3, 'A', '2024-25'), -- Dr. Rajesh Kumar, Data Structures, A-101, Friday 9-10
(7, 3, 1, 26, 3, 'A', '2024-25'), -- Dr. Amit Verma, Operating Systems, A-101, Friday 10-11
(2, 2, 9, 27, 3, 'A', '2024-25'); -- Prof. Anita Sharma, DBMS Lab, LAB-2, Friday 11:15-12:15

-- Insert for Section B (different timings to avoid clashes)
INSERT INTO timetable (faculty_id, subject_id, room_id, timeslot_id, semester, section, academic_year) VALUES
(3, 6, 3, 1, 3, 'B', '2024-25'),  -- Dr. Vikram Singh, Digital Electronics, A-103, Monday 9-10
(4, 7, 2, 2, 3, 'B', '2024-25'),  -- Prof. Meera Patel, Microprocessors, A-102, Monday 10-11
(10, 8, 3, 3, 3, 'B', '2024-25'), -- Prof. Deepa Menon, Signal Processing, A-103, Monday 11:15-12:15
(3, 6, 3, 7, 3, 'B', '2024-25');  -- Dr. Vikram Singh, Digital Electronics, A-103, Tuesday 9-10