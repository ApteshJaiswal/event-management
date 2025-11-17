-- SQL script to create DB, tables and sample data for University Event Management System
CREATE DATABASE IF NOT EXISTS university_event_db;
USE university_event_db;

-- Departments
CREATE TABLE Department (
    dept_id INT PRIMARY KEY AUTO_INCREMENT,
    dept_name VARCHAR(100) NOT NULL,
    hod_name VARCHAR(100)
);

-- Students
CREATE TABLE Student (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    student_name VARCHAR(100) NOT NULL,
    roll_no VARCHAR(50) UNIQUE NOT NULL,
    dept_id INT,
    email VARCHAR(100),
    phone VARCHAR(15),
    FOREIGN KEY (dept_id) REFERENCES Department(dept_id)
);

-- Venue
CREATE TABLE Venue (
    venue_id INT PRIMARY KEY AUTO_INCREMENT,
    venue_name VARCHAR(100),
    capacity INT,
    location VARCHAR(100)
);

-- Coordinator
CREATE TABLE Coordinator (
    coord_id INT PRIMARY KEY AUTO_INCREMENT,
    coord_name VARCHAR(100),
    role VARCHAR(50),
    phone VARCHAR(15),
    email VARCHAR(100)
);

-- Event
CREATE TABLE Event (
    event_id INT PRIMARY KEY AUTO_INCREMENT,
    event_name VARCHAR(150),
    event_type VARCHAR(50),
    event_date DATE,
    venue_id INT,
    dept_id INT,
    coord_id INT,
    description TEXT,
    FOREIGN KEY (venue_id) REFERENCES Venue(venue_id),
    FOREIGN KEY (dept_id) REFERENCES Department(dept_id),
    FOREIGN KEY (coord_id) REFERENCES Coordinator(coord_id)
);

-- Registration
CREATE TABLE Registration (
    reg_id INT PRIMARY KEY AUTO_INCREMENT,
    event_id INT,
    student_id INT,
    reg_date DATE,
    status VARCHAR(20),
    FOREIGN KEY (event_id) REFERENCES Event(event_id),
    FOREIGN KEY (student_id) REFERENCES Student(student_id)
);

-- Sample data
INSERT INTO Department (dept_name, hod_name) VALUES
('Computer Science','Dr. Meena'), ('Mechanical','Dr. Rakesh'), ('Electrical','Dr. Sunil');

INSERT INTO Student (student_name, roll_no, dept_id, email, phone) VALUES
('Aptesh Jaiswal','CS101',1,'aptesh@univ.edu','9991112223'),
('Riya Sharma','ME102',2,'riya@univ.edu','8885554442'),
('Karan Singh','EE103',3,'karan@univ.edu','7774443332');

INSERT INTO Venue (venue_name, capacity, location) VALUES
('Auditorium',300,'Block A'),
('Seminar Hall',100,'Block B'),
('Open Ground',1000,'Main Campus');

INSERT INTO Coordinator (coord_name, role, phone, email) VALUES
('Prof. Ajay','Faculty','9998887776','ajay@univ.edu'),
('Neha Patel','Student','7776665554','neha@univ.edu');

INSERT INTO Event (event_name, event_type, event_date, venue_id, dept_id, coord_id, description) VALUES
('Tech Fest','Technical','2025-01-15',1,1,1,'A day-long technical festival with workshops and competitions.'),
('Robotics Workshop','Workshop','2025-02-10',2,2,2,'Hands-on robotics workshop for beginners.');

INSERT INTO Registration (event_id, student_id, reg_date, status) VALUES
(1,1,'2024-12-20','Confirmed'),
(2,2,'2024-12-22','Pending');
