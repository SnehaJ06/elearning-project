from flask import render_template, url_for, flash, redirect, request, abort, jsonify
from flask_login import login_user, logout_user, current_user, login_required
from app import app, db
from models import User, Course, Module, ModuleCompletion, Enrollment, EnrollmentLog, Assignment, AssignmentSubmission
from forms import (LoginForm, RegistrationForm, CourseForm, ModuleForm, AssignmentForm, 
                  AssignmentSubmissionForm, GradeSubmissionForm, ProfileForm)
from datetime import datetime
from sqlalchemy import func, desc
import logging

# Home page
@app.route('/')
def index():
    # Get some featured courses
    featured_courses = Course.query.order_by(func.random()).limit(3).all()
    return render_template('index.html', featured_courses=featured_courses)

# Authentication Routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('auth/login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            role=form.role.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Your account has been created! You can now log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

# Dashboard Routes
@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.is_instructor():
        return redirect(url_for('instructor_dashboard'))
    else:
        return redirect(url_for('student_dashboard'))

@app.route('/dashboard/student')
@login_required
def student_dashboard():
    if not current_user.is_student():
        flash('Access denied. You are not registered as a student.', 'danger')
        return redirect(url_for('dashboard'))
    
    # Get enrolled courses
    enrollments = current_user.enrollments.order_by(Enrollment.enrolled_at.desc()).all()
    
    # Get recent assignments
    recent_assignments = Assignment.query.join(Course).join(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == Course.id,
        Assignment.course_id == Course.id
    ).order_by(Assignment.due_date.desc()).limit(5).all()
    
    # Get upcoming due assignments
    upcoming_assignments = Assignment.query.join(Course).join(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == Course.id,
        Assignment.course_id == Course.id,
        Assignment.due_date >= datetime.utcnow()
    ).order_by(Assignment.due_date.asc()).limit(5).all()
    
    return render_template('dashboard/student.html', 
                          enrollments=enrollments,
                          recent_assignments=recent_assignments,
                          upcoming_assignments=upcoming_assignments)

@app.route('/dashboard/instructor')
@login_required
def instructor_dashboard():
    if not current_user.is_instructor():
        flash('Access denied. You are not registered as an instructor.', 'danger')
        return redirect(url_for('dashboard'))
    
    # Get instructor's courses
    courses = current_user.courses_created.order_by(Course.created_at.desc()).all()
    
    # Get recent submissions that need grading
    needs_grading = AssignmentSubmission.query.join(Assignment).join(Course).filter(
        Course.instructor_id == current_user.id,
        AssignmentSubmission.grade == None
    ).order_by(AssignmentSubmission.submitted_at.desc()).limit(10).all()
    
    return render_template('dashboard/instructor.html', 
                          courses=courses,
                          needs_grading=needs_grading)

# Course Routes
@app.route('/courses')
def courses():
    # Get all courses with pagination
    page = request.args.get('page', 1, type=int)
    courses = Course.query.order_by(Course.created_at.desc()).paginate(
        page=page, per_page=9, error_out=False)
    
    return render_template('courses/index.html', courses=courses)

@app.route('/courses/create', methods=['GET', 'POST'])
@login_required
def create_course():
    if not current_user.is_instructor():
        flash('Only instructors can create courses.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(
            title=form.title.data,
            description=form.description.data,
            image_url=form.image_url.data,
            instructor_id=current_user.id
        )
        db.session.add(course)
        db.session.commit()
        flash('Your course has been created!', 'success')
        return redirect(url_for('instructor_dashboard'))
    
    return render_template('courses/create.html', form=form)

@app.route('/courses/<int:course_id>')
def view_course(course_id):
    course = Course.query.get_or_404(course_id)
    modules = course.modules.order_by(Module.order).all()
    
    # Check if user is enrolled
    enrolled = False
    progress = 0
    if current_user.is_authenticated and current_user.is_student():
        enrollment = Enrollment.query.filter_by(
            student_id=current_user.id, course_id=course.id).first()
        enrolled = enrollment is not None
        if enrolled:
            progress = course.get_progress(current_user.id)
    
    # Get assignments for this course
    assignments = course.assignments.order_by(Assignment.due_date).all()
    
    return render_template('courses/view.html', 
                          course=course, 
                          modules=modules,
                          assignments=assignments,
                          enrolled=enrolled,
                          progress=progress)

@app.route('/courses/<int:course_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_course(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Verify ownership
    if course.instructor_id != current_user.id:
        flash('You can only edit your own courses.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = CourseForm()
    if form.validate_on_submit():
        course.title = form.title.data
        course.description = form.description.data
        course.image_url = form.image_url.data
        course.updated_at = datetime.utcnow()
        db.session.commit()
        flash('Your course has been updated!', 'success')
        return redirect(url_for('view_course', course_id=course.id))
    
    # Pre-populate form
    if request.method == 'GET':
        form.title.data = course.title
        form.description.data = course.description
        form.image_url.data = course.image_url
    
    return render_template('courses/edit.html', form=form, course=course)

@app.route('/courses/<int:course_id>/enroll', methods=['POST'])
@login_required
def enroll_course(course_id):
    if not current_user.is_student():
        flash('Only students can enroll in courses.', 'danger')
        return redirect(url_for('view_course', course_id=course_id))
    
    course = Course.query.get_or_404(course_id)
    
    # Check if already enrolled
    existing_enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=course.id).first()
    
    if existing_enrollment:
        flash('You are already enrolled in this course.', 'info')
    else:
        enrollment = Enrollment(student_id=current_user.id, course_id=course.id)
        db.session.add(enrollment)
        db.session.commit()  # Commit to get the enrollment ID
        
        # Add enrollment log
        enrollment_log = EnrollmentLog(
            enrollment_id=enrollment.id,
            activity_type='enrolled',
            activity_detail=f'Enrolled in {course.title}'
        )
        db.session.add(enrollment_log)
        db.session.commit()
        
        flash('You have successfully enrolled in this course!', 'success')
    
    return redirect(url_for('view_course', course_id=course_id))

@app.route('/courses/<int:course_id>/module/create', methods=['GET', 'POST'])
@login_required
def create_module(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Verify ownership
    if course.instructor_id != current_user.id:
        flash('You can only add modules to your own courses.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = ModuleForm()
    if form.validate_on_submit():
        # Get the highest order value for this course
        highest_order = db.session.query(func.max(Module.order)).filter(
            Module.course_id == course_id).scalar() or 0
        
        module = Module(
            title=form.title.data,
            content=form.content.data,
            order=highest_order + 1,
            course_id=course.id
        )
        db.session.add(module)
        db.session.commit()
        flash('Module has been added to the course!', 'success')
        return redirect(url_for('view_course', course_id=course.id))
    
    form.course_id.data = course.id
    return render_template('courses/create_module.html', form=form, course=course)

@app.route('/modules/<int:module_id>/complete', methods=['POST'])
@login_required
def complete_module(module_id):
    if not current_user.is_student():
        flash('Only students can complete modules.', 'danger')
        return redirect(url_for('dashboard'))
    
    module = Module.query.get_or_404(module_id)
    
    # Verify enrollment
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=module.course_id).first()
    
    if not enrollment:
        flash('You must be enrolled in this course to complete modules.', 'danger')
        return redirect(url_for('view_course', course_id=module.course_id))
    
    # Check if already completed
    existing_completion = ModuleCompletion.query.filter_by(
        student_id=current_user.id, module_id=module.id).first()
    
    if existing_completion:
        flash('You have already completed this module.', 'info')
    else:
        completion = ModuleCompletion(
            student_id=current_user.id,
            module_id=module.id
        )
        db.session.add(completion)
        
        # Add enrollment log
        log = EnrollmentLog(
            enrollment_id=enrollment.id,
            activity_type='completed_module',
            activity_detail=f'Completed module: {module.title}'
        )
        db.session.add(log)
        db.session.commit()
        
        flash('Module marked as completed!', 'success')
    
    return redirect(url_for('view_course', course_id=module.course_id))

# Assignment Routes
@app.route('/courses/<int:course_id>/assignments/create', methods=['GET', 'POST'])
@login_required
def create_assignment(course_id):
    course = Course.query.get_or_404(course_id)
    
    # Verify ownership
    if course.instructor_id != current_user.id:
        flash('You can only add assignments to your own courses.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = AssignmentForm()
    if form.validate_on_submit():
        assignment = Assignment(
            title=form.title.data,
            description=form.description.data,
            course_id=course.id,
            due_date=form.due_date.data,
            points=form.points.data
        )
        db.session.add(assignment)
        db.session.commit()
        flash('Assignment has been created!', 'success')
        return redirect(url_for('view_course', course_id=course.id))
    
    form.course_id.data = course.id
    return render_template('assignments/create.html', form=form, course=course)

@app.route('/assignments/<int:assignment_id>', methods=['GET'])
def view_assignment(assignment_id):
    assignment = Assignment.query.get_or_404(assignment_id)
    course = assignment.course
    
    # If student, check if enrolled
    if current_user.is_authenticated and current_user.is_student():
        enrollment = Enrollment.query.filter_by(
            student_id=current_user.id, course_id=course.id).first()
        
        if not enrollment:
            flash('You must be enrolled in this course to view assignments.', 'danger')
            return redirect(url_for('view_course', course_id=course.id))
        
        # Check if already submitted
        submission = AssignmentSubmission.query.filter_by(
            student_id=current_user.id, assignment_id=assignment.id).first()
        
        return render_template('assignments/view.html', 
                              assignment=assignment, 
                              course=course,
                              submission=submission)
    
    # If instructor, show submissions
    elif current_user.is_authenticated and current_user.is_instructor():
        if course.instructor_id != current_user.id:
            flash('You can only view assignments for your own courses.', 'danger')
            return redirect(url_for('dashboard'))
        
        submissions = assignment.submissions.all()
        return render_template('assignments/view.html', 
                              assignment=assignment, 
                              course=course,
                              submissions=submissions)
    
    # If not logged in
    flash('Please log in to view assignment details.', 'info')
    return redirect(url_for('login'))

@app.route('/assignments/<int:assignment_id>/submit', methods=['GET', 'POST'])
@login_required
def submit_assignment(assignment_id):
    if not current_user.is_student():
        flash('Only students can submit assignments.', 'danger')
        return redirect(url_for('dashboard'))
    
    assignment = Assignment.query.get_or_404(assignment_id)
    course = assignment.course
    
    # Verify enrollment
    enrollment = Enrollment.query.filter_by(
        student_id=current_user.id, course_id=course.id).first()
    
    if not enrollment:
        flash('You must be enrolled in this course to submit assignments.', 'danger')
        return redirect(url_for('view_course', course_id=course.id))
    
    # Check if already submitted
    existing_submission = AssignmentSubmission.query.filter_by(
        student_id=current_user.id, assignment_id=assignment.id).first()
    
    if existing_submission:
        flash('You have already submitted this assignment.', 'info')
        return redirect(url_for('view_assignment', assignment_id=assignment.id))
    
    form = AssignmentSubmissionForm()
    if form.validate_on_submit():
        submission = AssignmentSubmission(
            assignment_id=assignment.id,
            student_id=current_user.id,
            content=form.content.data
        )
        db.session.add(submission)
        
        # Add enrollment log
        log = EnrollmentLog(
            enrollment_id=enrollment.id,
            activity_type='submitted_assignment',
            activity_detail=f'Submitted assignment: {assignment.title}'
        )
        db.session.add(log)
        db.session.commit()
        
        flash('Your assignment has been submitted!', 'success')
        return redirect(url_for('view_assignment', assignment_id=assignment.id))
    
    # Pass the current datetime to the template
    now = datetime.utcnow()
    return render_template('assignments/submit.html', form=form, assignment=assignment, course=course, now=now)

@app.route('/submissions/<int:submission_id>/grade', methods=['GET', 'POST'])
@login_required
def grade_submission(submission_id):
    if not current_user.is_instructor():
        flash('Only instructors can grade submissions.', 'danger')
        return redirect(url_for('dashboard'))
    
    submission = AssignmentSubmission.query.get_or_404(submission_id)
    assignment = submission.assignment
    course = assignment.course
    
    # Verify ownership
    if course.instructor_id != current_user.id:
        flash('You can only grade assignments for your own courses.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = GradeSubmissionForm()
    if form.validate_on_submit():
        submission.grade = form.grade.data
        submission.feedback = form.feedback.data
        submission.graded_at = datetime.utcnow()
        db.session.commit()
        
        flash('The submission has been graded!', 'success')
        return redirect(url_for('view_assignment', assignment_id=assignment.id))
    
    # Pre-populate form if already graded
    if request.method == 'GET' and submission.grade is not None:
        form.grade.data = submission.grade
        form.feedback.data = submission.feedback
    
    return render_template('assignments/grade.html', 
                          form=form, 
                          submission=submission, 
                          assignment=assignment, 
                          course=course)

# Profile Routes
@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm(current_user.username, current_user.email)
    
    if form.validate_on_submit():
        current_user.username = form.username.data
        current_user.email = form.email.data
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        db.session.commit()
        flash('Your profile has been updated!', 'success')
        return redirect(url_for('profile'))
    
    elif request.method == 'GET':
        form.username.data = current_user.username
        form.email.data = current_user.email
        form.first_name.data = current_user.first_name
        form.last_name.data = current_user.last_name
    
    return render_template('profile.html', form=form)

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', error_code=404, error_message="Page not found"), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('error.html', error_code=500, error_message="Internal server error"), 500
