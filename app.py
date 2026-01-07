from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import mysql.connector
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Database configuration
DB_CONFIG = {
    'host': 'UmaBoddeti123.mysql.pythonanywhere-services.com',
    'user': 'UmaBoddeti123',
    'password': 'YOUR_PASSWORD_HERE',  # Update this after cloning
    'database': 'UmaBoddeti123$ruralithub_learning'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

def create_all_tables():
    try:
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        # Create all required tables
        tables = {
            'users': """
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    full_name VARCHAR(100),
                    email VARCHAR(100) UNIQUE,
                    password VARCHAR(255),
                    phone VARCHAR(20),
                    role VARCHAR(50),
                    education_level VARCHAR(100),
                    experience_level VARCHAR(100),
                    country VARCHAR(100),
                    timezone VARCHAR(50),
                    learning_goal TEXT,
                    status VARCHAR(20) DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'materials': """
                CREATE TABLE IF NOT EXISTS materials (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    course VARCHAR(255),
                    type VARCHAR(50) NOT NULL,
                    file_url TEXT NOT NULL,
                    description TEXT,
                    file_size VARCHAR(50),
                    tags TEXT,
                    difficulty_level VARCHAR(50) DEFAULT 'Beginner',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'sessions': """
                CREATE TABLE IF NOT EXISTS sessions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    instructor VARCHAR(255) NOT NULL,
                    session_date DATE NOT NULL,
                    session_time TIME NOT NULL,
                    description TEXT,
                    duration VARCHAR(100),
                    zoom_link TEXT,
                    meeting_id VARCHAR(100),
                    passcode VARCHAR(100),
                    status VARCHAR(50) DEFAULT 'Scheduled',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'recordings': """
                CREATE TABLE IF NOT EXISTS recordings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    course VARCHAR(255),
                    recording_date DATE NOT NULL,
                    duration VARCHAR(100),
                    video_url TEXT NOT NULL,
                    description TEXT,
                    thumbnail_url TEXT,
                    topics_covered TEXT,
                    quality VARCHAR(20) DEFAULT '1080p',
                    views INT DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'assessments': """
                CREATE TABLE IF NOT EXISTS assessments (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    course VARCHAR(255),
                    type VARCHAR(50) NOT NULL,
                    due_date DATE,
                    github_url TEXT,
                    document_url TEXT,
                    instructions TEXT,
                    total_marks INT DEFAULT 100,
                    passing_marks INT DEFAULT 60,
                    rubric TEXT,
                    estimated_time VARCHAR(100),
                    difficulty_level VARCHAR(50) DEFAULT 'Medium',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'attendance': """
                CREATE TABLE IF NOT EXISTS attendance (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    student_name VARCHAR(255) NOT NULL,
                    course VARCHAR(255),
                    session_name VARCHAR(255),
                    attendance_date DATE NOT NULL,
                    status VARCHAR(50) NOT NULL,
                    student_email VARCHAR(255),
                    join_time TIME,
                    leave_time TIME,
                    participation_score INT DEFAULT 0,
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            'certifications': """
                CREATE TABLE IF NOT EXISTS certifications (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    course VARCHAR(255),
                    status VARCHAR(50) DEFAULT 'In Progress',
                    progress INT DEFAULT 0,
                    requirements TEXT,
                    certificate_url TEXT,
                    issued_date DATE,
                    expiry_date DATE,
                    badge_url TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """
        }
        
        for table_name, query in tables.items():
            cursor.execute(query)
        
        connection.commit()
        cursor.close()
        connection.close()
        return True
        
    except Exception as e:
        print(f"Error creating tables: {e}")
        return False

# Serve static files
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

# API Routes
@app.route('/register', methods=['POST'])
def register():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Check for duplicate email
        cursor.execute("SELECT email FROM users WHERE email = %s", (request.form.get('email'),))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return jsonify({'error': 'Email already exists'}), 400
        
        # Insert new user
        insert_query = """
        INSERT INTO users (full_name, email, password, phone, role, education_level, experience_level, country, timezone, learning_goal)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('full_name'),
            request.form.get('email'),
            request.form.get('password'),
            request.form.get('phone'),
            request.form.get('role'),
            request.form.get('education_level'),
            request.form.get('experience_level'),
            request.form.get('country'),
            request.form.get('timezone'),
            request.form.get('learning_goal')
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Registration successful'}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/sign-in', methods=['POST'])
def sign_in():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT email, password, status, role FROM users WHERE email = %s", (request.form.get('email'),))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        email, password, status, db_role = user
        
        if (password == request.form.get('password') and 
            db_role.lower() == request.form.get('role').lower() and 
            status == 'approved'):
            return jsonify({'message': 'Sign in successful', 'email': email, 'role': db_role.capitalize()}), 200
        
        if status != 'approved':
            return jsonify({'error': 'Account pending approval'}), 403
            
        return jsonify({'error': 'Invalid credentials'}), 401
        
    except Exception as e:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/dashboard-data', methods=['GET'])
def get_dashboard_data():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        data = {}
        
        # Get sessions
        cursor.execute("SELECT id, title, instructor, session_date, session_time FROM sessions ORDER BY session_date DESC LIMIT 3")
        data['sessions'] = [{'id': row[0], 'title': row[1], 'instructor': row[2], 'date': str(row[3]), 'time': str(row[4])} for row in cursor.fetchall()]
        
        # Get materials
        cursor.execute("SELECT id, name, type, course FROM materials ORDER BY created_at DESC LIMIT 3")
        data['materials'] = [{'id': row[0], 'name': row[1], 'type': row[2], 'course': row[3]} for row in cursor.fetchall()]
        
        # Get recordings
        cursor.execute("SELECT id, title, recording_date, duration FROM recordings ORDER BY recording_date DESC LIMIT 3")
        data['recordings'] = [{'id': row[0], 'title': row[1], 'date': str(row[2]), 'duration': row[3]} for row in cursor.fetchall()]
        
        # Get assessments
        cursor.execute("SELECT id, name, due_date FROM assessments ORDER BY due_date DESC LIMIT 3")
        data['assessments'] = [{'id': row[0], 'name': row[1], 'due_date': str(row[2])} for row in cursor.fetchall()]
        
        # Get attendance
        cursor.execute("SELECT id, student_name, session_name, attendance_date, status FROM attendance ORDER BY attendance_date DESC LIMIT 3")
        data['attendance'] = [{'id': row[0], 'student_name': row[1], 'session_name': row[2], 'date': str(row[3]), 'status': row[4]} for row in cursor.fetchall()]
        
        # Get certifications
        cursor.execute("SELECT id, name, status, progress FROM certifications ORDER BY created_at DESC LIMIT 3")
        data['certifications'] = [{'id': row[0], 'name': row[1], 'status': row[2], 'progress': row[3]} for row in cursor.fetchall()]
        
        cursor.close()
        connection.close()
        
        return jsonify(data), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/materials', methods=['GET'])
def get_materials():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM materials ORDER BY created_at DESC")
        materials = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        material_list = []
        for material in materials:
            material_list.append({
                'id': material[0],
                'name': material[1],
                'course': material[2],
                'type': material[3],
                'file_url': material[4],
                'description': material[5],
                'file_size': material[6],
                'tags': material[7],
                'difficulty_level': material[8]
            })
        
        return jsonify({'materials': material_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/admin/materials', methods=['POST'])
def add_material():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO materials (name, course, type, file_url, description, file_size, tags, difficulty_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('name'),
            request.form.get('course'),
            request.form.get('type'),
            request.form.get('file_url'),
            request.form.get('description'),
            request.form.get('file_size'),
            request.form.get('tags'),
            request.form.get('difficulty_level')
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Material added successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

# Initialize tables on startup
create_all_tables()

if __name__ == '__main__':
    app.run(debug=True)