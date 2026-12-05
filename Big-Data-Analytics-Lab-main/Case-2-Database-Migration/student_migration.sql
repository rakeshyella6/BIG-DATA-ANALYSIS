-- Case 2: College Student Database Migration (Part A: MySQL)

-- Step 2: Create database and table
DROP DATABASE IF EXISTS college_db;
CREATE DATABASE college_db;
USE college_db;

CREATE TABLE student (
    student_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(20),
    semester INT,
    email VARCHAR(100) UNIQUE,
    cgpa DECIMAL(3,1)
);

-- Step 3: Insert six student records
INSERT INTO student VALUES
('S101','Ananya','CSE',6,'ananya@gmail.com',9.2),
('S102','Rahul','ECE',6,'rahul@gmail.com',8.1),
('S103','Meera','ISE',6,'meera@gmail.com',8.8),
('S104','Arjun','ME',6,'arjun@gmail.com',7.5),
('S105','Sneha','CSE',6,'sneha@gmail.com',7.9),
('S106','Kiran','ECE',6,'kiran@gmail.com',8.3);

-- Step 4: Execute MySQL queries

-- Query 1: Display all students
SELECT * FROM student;

-- Query 2: Students with CGPA >= 8.5
SELECT name, cgpa FROM student WHERE cgpa >= 8.5;

-- Query 3: Sort by CGPA descending
SELECT name, department, cgpa FROM student ORDER BY cgpa DESC;

-- Query 4: Department-wise student count
SELECT department, COUNT(*) AS total_students FROM student GROUP BY department ORDER BY department;

-- Query 5: Total student count
SELECT COUNT(*) FROM student;
