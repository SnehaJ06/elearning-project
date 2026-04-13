from datetime import datetime
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'student' or 'instructor'
    first_name = db.Column(db.String(64))
    last_name = db.Column(db.String(64))
    profile_pic = db.Column(db.String(256))
    date_joined = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    courses_created = db.relationship('Course', backref='instructor', lazy='dynamic', 
                                     foreign_keys='Course.instructor_id')
    enrollments = db.relationship('Enrollment', backref='student', lazy='dynamic', 
                                 foreign_keys='Enrollment.student_id')
    assignments_submitted = db.relationship('AssignmentSubmission', backref='student', lazy='dynamic', 
                                          foreign_keys='AssignmentSubmission.student_id')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_instructor(self):
        return self.role == 'instructor'
    
    def is_student(self):
        return self.role == 'student'
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}" if self.first_name and self.last_name else self.username

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(256))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    instructor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    # Relationships
    modules = db.relationship('Module', backref='course', lazy='dynamic', cascade='all, delete-orphan')
    enrollments = db.relationship('Enrollment', backref='course', lazy='dynamic', cascade='all, delete-orphan')
    assignments = db.relationship('Assignment', backref='course', lazy='dynamic', cascade='all, delete-orphan')
    
    def get_progress(self, student_id):
        # Calculate student progress in this course
        from sqlalchemy import func
        
        total_modules = self.modules.count()
        if total_modules == 0:
            return 0
            
        completed_modules = ModuleCompletion.query.join(Module).filter(
            Module.course_id == self.id,
            ModuleCompletion.student_id == student_id
        ).count()
        
        return int((completed_modules / total_modules) * 100)

class Module(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    content = db.Column(db.Text)
    order = db.Column(db.Integer, default=0)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    completions = db.relationship('ModuleCompletion', backref='module', lazy='dynamic', cascade='all, delete-orphan')

class ModuleCompletion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'), nullable=False)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Define unique constraint to ensure a student can complete a module only once
    __table_args__ = (db.UniqueConstraint('student_id', 'module_id', name='uix_module_completion'),)

class Enrollment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_accessed = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Define unique constraint to ensure a student can enroll in a course only once
    __table_args__ = (db.UniqueConstraint('student_id', 'course_id', name='uix_enrollment'),)

class EnrollmentLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    enrollment_id = db.Column(db.Integer, db.ForeignKey('enrollment.id'), nullable=False)
    activity_type = db.Column(db.String(64), nullable=False)  # e.g., 'viewed', 'completed'
    activity_detail = db.Column(db.String(256))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    enrollment = db.relationship('Enrollment', backref='logs', foreign_keys=[enrollment_id])

class Assignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    due_date = db.Column(db.DateTime)
    points = db.Column(db.Integer, default=100)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    submissions = db.relationship('AssignmentSubmission', backref='assignment', lazy='dynamic', cascade='all, delete-orphan')

class AssignmentSubmission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, db.ForeignKey('assignment.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    grade = db.Column(db.Float, nullable=True)
    feedback = db.Column(db.Text)
    graded_at = db.Column(db.DateTime)
    
    # Define unique constraint to ensure a student can submit an assignment only once
    __table_args__ = (db.UniqueConstraint('assignment_id', 'student_id', name='uix_assignment_submission'),)
    
    def is_late(self):
        return self.submitted_at > self.assignment.due_date if self.assignment.due_date else False
