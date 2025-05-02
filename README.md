# E-Learning Platform

A comprehensive e-learning platform designed to streamline online education through interactive course management, robust student-instructor communication, and adaptive learning technologies.

## Features

- **Multi-role Authentication**: Separate interfaces for students and instructors
- **Course Management**: Create, edit, and manage courses with rich content
- **Module System**: Organize course content into structured modules
- **Assignment Tracking**: Create assignments, collect submissions, and track grades
- **User Dashboards**: Role-specific dashboards with action items
- **YouTube Integration**: Embed videos directly in course modules
- **Progress Tracking**: Track student completion across courses

## Tech Stack

- **Backend**: Python Flask
- **Database**: PostgreSQL (web deployment) / MySQL (local development)
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF
- **ORM**: SQLAlchemy

## Local Setup with MySQL

### Prerequisites

- Python 3.8+
- MySQL server
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd e-learning-platform
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements-local.txt
   ```

4. **Set up the MySQL database**

   - Create a MySQL database for the application
   - Run the schema creation script:
     ```bash
     mysql -u <username> -p < schema-mysql.sql
     ```
   - Or manually create a database and import the schema through MySQL Workbench or other clients

5. **Configure environment variables**

   - Copy `.env.mysql` to `.env`:
     ```bash
     cp .env.mysql .env
     ```
   - Edit `.env` with your MySQL database credentials:
     ```
     DATABASE_URL=mysql+pymysql://username:password@localhost/elearning_db
     SESSION_SECRET=your_secret_key_here
     FLASK_DEBUG=True
     ```

6. **Run the application**

   ```bash
   python main.py
   ```

7. **Access the application**

   Open your browser and navigate to `http://localhost:5000`

## Default Users

The application comes with pre-configured users for testing:

| Username    | Email                | Password    | Role       |
|-------------|----------------------|------------|------------|
| admin       | admin@example.com    | password123 | Instructor |
| prof_smith  | smith@example.com    | password123 | Instructor |
| student1    | student1@example.com | password123 | Student    |

## Web Deployment

The platform is configured for easy deployment on Replit and other cloud platforms.

## Project Structure

- `/static` - CSS, JavaScript, and image assets
- `/templates` - HTML templates for all pages
- `/app.py` - Main application setup and configuration
- `/models.py` - Database models and relationships
- `/forms.py` - Form definitions for all site interactions
- `/routes.py` - Route handlers and business logic
- `/seed_data.py` - Initial data for testing
- `/main.py` - Application entry point
- `/schema-mysql.sql` - MySQL database schema

## Development Workflow

### Working with VSCode

1. Install the Python, SQLTools, and SQLAlchemy extensions
2. Open the project folder in VSCode
3. Select your virtual environment as the Python interpreter
4. Use the integrated terminal to run commands
5. Use the SQLTools extension to connect to your MySQL database for direct query execution

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open-source and available under the MIT License.