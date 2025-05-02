-- MySQL schema for E-Learning Platform

-- Drop existing database if needed (careful with this in production!)
-- DROP DATABASE IF EXISTS elearning_db;

-- Create database
CREATE DATABASE IF NOT EXISTS elearning_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Use the database
USE elearning_db;

-- Users table
CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    role VARCHAR(20) NOT NULL,
    first_name VARCHAR(64),
    last_name VARCHAR(64),
    profile_pic VARCHAR(256),
    date_joined TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- Courses table
CREATE TABLE IF NOT EXISTS course (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    description TEXT,
    image_url VARCHAR(256),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    instructor_id INT NOT NULL,
    FOREIGN KEY (instructor_id) REFERENCES user(id)
) ENGINE=InnoDB;

-- Modules table
CREATE TABLE IF NOT EXISTS module (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    content TEXT,
    `order` INT DEFAULT 0,
    course_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES course(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Module completions
CREATE TABLE IF NOT EXISTS module_completion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    module_id INT NOT NULL,
    completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uix_module_completion (student_id, module_id),
    FOREIGN KEY (student_id) REFERENCES user(id),
    FOREIGN KEY (module_id) REFERENCES module(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Enrollments
CREATE TABLE IF NOT EXISTS enrollment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrolled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_accessed TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uix_enrollment (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES user(id),
    FOREIGN KEY (course_id) REFERENCES course(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Enrollment logs
CREATE TABLE IF NOT EXISTS enrollment_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    enrollment_id INT NOT NULL,
    activity_type VARCHAR(64) NOT NULL,
    activity_detail VARCHAR(256),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (enrollment_id) REFERENCES enrollment(id)
) ENGINE=InnoDB;

-- Assignments
CREATE TABLE IF NOT EXISTS assignment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    description TEXT,
    course_id INT NOT NULL,
    due_date DATETIME,
    points INT DEFAULT 100,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES course(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Assignment submissions
CREATE TABLE IF NOT EXISTS assignment_submission (
    id INT AUTO_INCREMENT PRIMARY KEY,
    assignment_id INT NOT NULL,
    student_id INT NOT NULL,
    content TEXT,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    grade FLOAT,
    feedback TEXT,
    graded_at DATETIME,
    UNIQUE KEY uix_assignment_submission (assignment_id, student_id),
    FOREIGN KEY (assignment_id) REFERENCES assignment(id) ON DELETE CASCADE,
    FOREIGN KEY (student_id) REFERENCES user(id)
) ENGINE=InnoDB;

-- Initial admin user (password: admin123)
INSERT INTO user (username, email, password_hash, role, first_name, last_name)
VALUES 
('admin', 'admin@example.com', 'pbkdf2:sha256:260000$1BHOVUlXrcKYfEUg$39d0f5d43fa1ddda6ca4be6b9aa587e64fbf9387ee3c63c0c010ef22f59a4f33', 'instructor', 'Admin', 'User');

-- Sample instructor users
INSERT INTO user (username, email, password_hash, role, first_name, last_name)
VALUES 
('prof_smith', 'smith@example.com', 'pbkdf2:sha256:260000$2MfJRKAF7qvFHBTi$77cda8d50a025430da85c552c0dbe6af107b4c4a29f4b0a0cd1cfd3e0ec0ab14', 'instructor', 'John', 'Smith'),
('prof_johnson', 'johnson@example.com', 'pbkdf2:sha256:260000$2MfJRKAF7qvFHBTi$77cda8d50a025430da85c552c0dbe6af107b4c4a29f4b0a0cd1cfd3e0ec0ab14', 'instructor', 'Emily', 'Johnson'),
('tech_expert', 'techexpert@example.com', 'pbkdf2:sha256:260000$2MfJRKAF7qvFHBTi$77cda8d50a025430da85c552c0dbe6af107b4c4a29f4b0a0cd1cfd3e0ec0ab14', 'instructor', 'Alex', 'Tech');

-- Sample student users
INSERT INTO user (username, email, password_hash, role, first_name, last_name)
VALUES 
('student1', 'student1@example.com', 'pbkdf2:sha256:260000$2MfJRKAF7qvFHBTi$77cda8d50a025430da85c552c0dbe6af107b4c4a29f4b0a0cd1cfd3e0ec0ab14', 'student', 'Sarah', 'Jones'),
('student2', 'student2@example.com', 'pbkdf2:sha256:260000$2MfJRKAF7qvFHBTi$77cda8d50a025430da85c552c0dbe6af107b4c4a29f4b0a0cd1cfd3e0ec0ab14', 'student', 'Mike', 'Thompson');

-- NOTE: This is just the schema. The seed_data.py script should be used to populate the database with courses, modules, and assignments