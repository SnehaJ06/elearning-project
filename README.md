# E-Learning Platform

A comprehensive e-learning platform built with Flask, featuring course management, video content, assignments, and student enrollment.

## Features

- **User Authentication**: Login, registration and profile management for students and instructors
- **Course Management**: Create, view, and edit courses with rich content including YouTube videos
- **Module System**: Organize course content into modules with video embeds
- **Assignment System**: Create assignments, submit answers, and grade submissions
- **Enrollment Tracking**: Track student enrollment and progress
- **Responsive Design**: Beautiful UI that works on all devices

## Getting Started

Follow these instructions to set up and run the project locally on your machine.

### Prerequisites

- Python 3.10 or higher
- PostgreSQL database
- pip (Python package manager)

### Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd e-learning-platform
```

2. **Create a virtual environment**

```bash
python -m venv venv
```

3. **Activate the virtual environment**

On Windows:
```bash
venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**

```bash
pip install -r requirements.txt
```

5. **Set up PostgreSQL**

Create a PostgreSQL database and user, then set the DATABASE_URL environment variable:

```bash
export DATABASE_URL="postgresql://username:password@localhost/dbname"
# Or on Windows
set DATABASE_URL=postgresql://username:password@localhost/dbname
```

Or create a `.env` file in the project root with:

```
DATABASE_URL=postgresql://username:password@localhost/dbname
SESSION_SECRET=your_secret_key
```

6. **Initialize the database and run the application**

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
python -c "from app import app; from seed_data import seed_database; app.app_context().push(); seed_database()"
python main.py
```

7. **Access the application**

Open your browser and navigate to [http://localhost:5000](http://localhost:5000)

### Login Credentials

For testing, you can use the following accounts:

**Instructor Account:**
- Email: smith@example.com
- Password: password123

**Student Account:**
- Email: student1@example.com
- Password: password123

## Database Schema

The application uses the following database schema:

```sql
-- Users table
CREATE TABLE user (
    id SERIAL PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    role VARCHAR(20) NOT NULL,
    first_name VARCHAR(64),
    last_name VARCHAR(64),
    profile_pic VARCHAR(256),
    date_joined TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Courses table
CREATE TABLE course (
    id SERIAL PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    description TEXT,
    image_url VARCHAR(256),
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    updated_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    instructor_id INTEGER NOT NULL REFERENCES user(id)
);

-- Modules table
CREATE TABLE module (
    id SERIAL PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    content TEXT,
    order INTEGER DEFAULT 0,
    course_id INTEGER NOT NULL REFERENCES course(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Module completions
CREATE TABLE module_completion (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES user(id),
    module_id INTEGER NOT NULL REFERENCES module(id) ON DELETE CASCADE,
    completed_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    CONSTRAINT uix_module_completion UNIQUE (student_id, module_id)
);

-- Enrollments
CREATE TABLE enrollment (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES user(id),
    course_id INTEGER NOT NULL REFERENCES course(id) ON DELETE CASCADE,
    enrolled_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    last_accessed TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    CONSTRAINT uix_enrollment UNIQUE (student_id, course_id)
);

-- Enrollment logs
CREATE TABLE enrollment_log (
    id SERIAL PRIMARY KEY,
    enrollment_id INTEGER NOT NULL REFERENCES enrollment(id),
    activity_type VARCHAR(64) NOT NULL,
    activity_detail VARCHAR(256),
    timestamp TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Assignments
CREATE TABLE assignment (
    id SERIAL PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    description TEXT,
    course_id INTEGER NOT NULL REFERENCES course(id) ON DELETE CASCADE,
    due_date TIMESTAMP WITHOUT TIME ZONE,
    points INTEGER DEFAULT 100,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC')
);

-- Assignment submissions
CREATE TABLE assignment_submission (
    id SERIAL PRIMARY KEY,
    assignment_id INTEGER NOT NULL REFERENCES assignment(id) ON DELETE CASCADE,
    student_id INTEGER NOT NULL REFERENCES user(id),
    content TEXT,
    submitted_at TIMESTAMP WITHOUT TIME ZONE DEFAULT (NOW() AT TIME ZONE 'UTC'),
    grade FLOAT,
    feedback TEXT,
    graded_at TIMESTAMP WITHOUT TIME ZONE,
    CONSTRAINT uix_assignment_submission UNIQUE (assignment_id, student_id)
);
```

## Project Structure

```
e-learning-platform/
├── app.py                 # Flask application configuration
├── main.py                # Main entry point
├── models.py              # SQLAlchemy models
├── forms.py               # WTForms definitions
├── routes.py              # Flask routes
├── seed_data.py           # Database seed data
├── requirements.txt       # Python dependencies
├── static/                # Static files
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript
│   └── svg/               # SVG assets
└── templates/             # Jinja2 templates
    ├── assignments/       # Assignment templates
    ├── auth/              # Authentication templates
    ├── courses/           # Course templates
    └── dashboard/         # Dashboard templates
```

## Requirements File (requirements.txt)

```
email-validator
flask
flask-login
flask-sqlalchemy
flask-wtf
gunicorn
psycopg2-binary
sqlalchemy
werkzeug
wtforms
python-dotenv
```