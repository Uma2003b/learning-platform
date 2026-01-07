from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'ruralithub_learning'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

def create_course_registrations_table():
    try:
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS course_registrations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_name VARCHAR(100),
            category VARCHAR(100),
            full_name VARCHAR(100),
            email VARCHAR(100),
            phone VARCHAR(20),
            education_level VARCHAR(100),
            experience_level VARCHAR(100),
            current_status VARCHAR(100),
            learning_goal TEXT,
            country VARCHAR(100),
            timezone VARCHAR(50),
            preferred_learning_mode VARCHAR(50),
            weekly_time_commitment VARCHAR(50),
            preferred_study_time VARCHAR(50),
            career_goal VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE KEY unique_email_course (email, course_name)
        )
        """
        
        cursor.execute(create_table_query)
        connection.commit()
        cursor.close()
        connection.close()
        return True
        
    except mysql.connector.Error as err:
        print(f"Error creating table: {err}")
        return False

def create_users_table():
    try:
        connection = get_db_connection()
        if not connection:
            return False
        
        cursor = connection.cursor()
        
        create_table_query = """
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
        """
        
        cursor.execute(create_table_query)
        connection.commit()
        cursor.close()
        connection.close()
        return True
        
    except mysql.connector.Error as err:
        print(f"Error creating users table: {err}")
        return False

@app.route('/bootcamp-enroll', methods=['POST'])
def bootcamp_enroll():
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['bootcamp_name', 'full_name', 'email', 'phone', 'whatsapp', 'country', 'timezone', 
                          'education_level', 'field_of_study', 'graduation_status', 'current_status', 
                          'prior_knowledge', 'preferred_learning_mode', 'preferred_batch_time', 
                          'weekly_time_commitment']
        
        for field in required_fields:
            if not data.get(field) or data.get(field).strip() == '':
                return jsonify({'error': f'{field.replace("_", " ").title()} is required'}), 400
        
        # Connect to database
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Check for duplicate email
        cursor.execute("SELECT email FROM bootcamp_enrollments WHERE email = %s", (data.get('email'),))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return jsonify({'error': 'This email is already registered for a bootcamp'}), 400
        
        # Check for duplicate phone
        cursor.execute("SELECT phone FROM bootcamp_enrollments WHERE phone = %s AND phone != ''", (data.get('phone'),))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return jsonify({'error': 'This phone number is already registered for a bootcamp'}), 400
        
        # Insert data into bootcamp_enrollments table
        insert_query = """
        INSERT INTO bootcamp_enrollments 
        (bootcamp_name, full_name, email, phone, whatsapp, country, timezone, 
         education_level, field_of_study, graduation_status, current_status, 
         prior_knowledge, preferred_learning_mode, preferred_batch_time, 
         weekly_time_commitment, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            data.get('bootcamp_name'),
            data.get('full_name'),
            data.get('email'),
            data.get('phone'),
            data.get('whatsapp'),
            data.get('country'),
            data.get('timezone'),
            data.get('education_level'),
            data.get('field_of_study'),
            data.get('graduation_status'),
            data.get('current_status'),
            data.get('prior_knowledge'),
            data.get('preferred_learning_mode'),
            data.get('preferred_batch_time'),
            data.get('weekly_time_commitment'),
            datetime.now()
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Enrollment successful'}), 200
        
    except mysql.connector.Error as err:
        return jsonify({'error': f'Database error: {err}'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/course-register', methods=['POST'])
def course_register():
    try:
        print(f"Course registration request received: {request.form}")
        
        # Validate required fields
        required_fields = ['course', 'full_name', 'email', 'phone', 'education_level', 'experience_level', 
                          'current_status', 'learning_goal', 'country', 'timezone', 'preferred_learning_mode',
                          'weekly_time_commitment', 'preferred_study_time', 'career_goal']
        
        for field in required_fields:
            if not request.form.get(field) or request.form.get(field).strip() == '':
                print(f"Missing required field: {field}")
                return jsonify({'error': f'{field.replace("_", " ").title()} is required'}), 400
        
        # Connect to database
        connection = get_db_connection()
        if not connection:
            print("Database connection failed")
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Ensure course_registrations table exists
        create_course_registrations_table()
        
        # Check for duplicate email for the same course
        try:
            cursor.execute("SELECT email FROM course_registrations WHERE email = %s AND course_name = %s", 
                          (request.form.get('email'), request.form.get('course')))
            if cursor.fetchone():
                cursor.close()
                connection.close()
                print(f"Duplicate registration attempt: {request.form.get('email')} for {request.form.get('course')}")
                return jsonify({'error': 'You are already registered for this course'}), 400
        except mysql.connector.Error as table_err:
            print(f"Table check error: {table_err}")
            # Table might not exist, create it
            create_course_registrations_table()
        
        # Insert data into course_registrations table
        insert_query = """
        INSERT INTO course_registrations 
        (course_name, category, full_name, email, phone, education_level, experience_level, 
         current_status, learning_goal, country, timezone, preferred_learning_mode, 
         weekly_time_commitment, preferred_study_time, career_goal)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('course'),
            request.form.get('category'),
            request.form.get('full_name'),
            request.form.get('email'),
            request.form.get('phone'),
            request.form.get('education_level'),
            request.form.get('experience_level'),
            request.form.get('current_status'),
            request.form.get('learning_goal'),
            request.form.get('country'),
            request.form.get('timezone'),
            request.form.get('preferred_learning_mode'),
            request.form.get('weekly_time_commitment'),
            request.form.get('preferred_study_time'),
            request.form.get('career_goal')
        )
        
        print(f"Inserting course registration: {values}")
        cursor.execute(insert_query, values)
        connection.commit()
        
        cursor.close()
        connection.close()
        
        print("Course registration successful")
        return jsonify({'message': 'Registration successful'}), 200
        
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        return jsonify({'error': f'Database error: {err}'}), 500
    except Exception as e:
        print(f"Server error: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/register', methods=['POST'])
def register():
    try:
        print(f"Registration request received: {request.form}")
        
        # Validate required fields
        required_fields = ['full_name', 'email', 'password', 'phone', 'role', 'education_level', 
                          'experience_level', 'country', 'timezone', 'learning_goal']
        
        for field in required_fields:
            if not request.form.get(field) or request.form.get(field).strip() == '':
                print(f"Missing required field: {field}")
                return jsonify({'error': f'{field.replace("_", " ").title()} is required'}), 400
        
        # Connect to database
        connection = get_db_connection()
        if not connection:
            print("Database connection failed")
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Ensure users table exists
        create_users_table()
        
        # Check for duplicate email
        try:
            cursor.execute("SELECT email FROM users WHERE email = %s", (request.form.get('email'),))
            if cursor.fetchone():
                cursor.close()
                connection.close()
                print(f"Duplicate email: {request.form.get('email')}")
                return jsonify({'error': 'Email already exists'}), 400
        except mysql.connector.Error as table_err:
            print(f"Table check error: {table_err}")
            create_users_table()
        
        # Insert data into users table
        insert_query = """
        INSERT INTO users 
        (full_name, email, password, phone, role, education_level, experience_level, 
         country, timezone, learning_goal)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('full_name'),
            request.form.get('email'),
            request.form.get('password'),  # In production, hash this password
            request.form.get('phone'),
            request.form.get('role'),
            request.form.get('education_level'),
            request.form.get('experience_level'),
            request.form.get('country'),
            request.form.get('timezone'),
            request.form.get('learning_goal')
        )
        
        print(f"Inserting user registration: {values}")
        cursor.execute(insert_query, values)
        connection.commit()
        
        cursor.close()
        connection.close()
        
        print("Registration successful")
        return jsonify({'message': 'Registration successful'}), 200
        
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        return jsonify({'error': f'Database error: {err}'}), 500
    except Exception as e:
        print(f"Server error: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/sign-in', methods=['POST'])
def sign_in():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        create_users_table()
        
        # Get user from database
        cursor.execute("SELECT email, password, status, role FROM users WHERE email = %s", (request.form.get('email'),))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        email, password, status, db_role = user
        
        # Check credentials and approval
        if (password == request.form.get('password') and 
            db_role.lower() == request.form.get('role').lower() and 
            status == 'approved'):
            # Return role in proper format for frontend
            role_formatted = db_role.capitalize() if db_role else 'Student'
            return jsonify({'message': 'Sign in successful', 'email': email, 'role': role_formatted}), 200
        
        if status != 'approved':
            return jsonify({'error': 'Account pending approval. Please wait for admin approval.'}), 403
            
        return jsonify({'error': 'Invalid credentials'}), 401
        
    except Exception as e:
        return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/approve-user', methods=['POST'])
def approve_user():
    try:
        user_id = request.form.get('user_id')
        if not user_id:
            return jsonify({'error': 'User ID is required'}), 400
        
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("UPDATE users SET status = 'approved' WHERE id = %s", (user_id,))
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'User approved successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/pending-users', methods=['GET'])
def pending_users():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT id, full_name, email, role, created_at FROM users WHERE status = 'pending'")
        users = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        user_list = []
        for user in users:
            user_list.append({
                'id': user[0],
                'full_name': user[1],
                'email': user[2],
                'role': user[3],
                'created_at': str(user[4])
            })
        
        return jsonify({'users': user_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/debug-user', methods=['GET'])
def debug_user():
    try:
        email = request.args.get('email')
        if not email:
            return jsonify({'error': 'Email parameter required'}), 400
            
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT id, full_name, email, password, role, status FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
            
        return jsonify({
            'id': user[0],
            'full_name': user[1], 
            'email': user[2],
            'password': user[3],
            'role': user[4],
            'status': user[5]
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/check-user-simple', methods=['GET'])
def check_user_simple():
    try:
        email = request.args.get('email', 'uma2003z@gmail.com')
        
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT email, password, role, status FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not user:
            return jsonify({'found': False, 'message': f'No user found with email: {email}'}), 200
            
        return jsonify({
            'found': True,
            'email': user[0],
            'password': user[1],
            'role': user[2], 
            'status': user[3]
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/')
def home():
    return jsonify({'message': 'Rural-IT-Hub Learning Server is running!', 'status': 'OK'})

@app.route('/create-mock-user', methods=['GET'])
def create_mock_user():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Ensure users table exists
        create_users_table()
        
        # Check if mock user already exists
        cursor.execute("SELECT email FROM users WHERE email = %s", ('admin@test.com',))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return jsonify({'message': 'Mock user already exists'}), 200
        
        # Insert mock user
        insert_query = """
        INSERT INTO users 
        (full_name, email, password, phone, role, education_level, experience_level, 
         country, timezone, learning_goal, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            'Test Admin',
            'admin@test.com',
            'admin123',
            '1234567890',
            'Admin',
            'Bachelors',
            '3-5 years',
            'India',
            'UTC+5:30 (IST)',
            'Testing the system',
            'approved'
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return jsonify({
            'message': 'Mock user created successfully',
            'email': 'admin@test.com',
            'password': 'admin123',
            'role': 'Admin',
            'status': 'approved'
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/test-users-table', methods=['GET'])
def test_users_table():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Create table if not exists
        create_users_table()
        
        # Get all users
        cursor.execute("SELECT id, full_name, email, password, role, status FROM users")
        users = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        user_list = []
        for user in users:
            user_list.append({
                'id': user[0],
                'full_name': user[1],
                'email': user[2],
                'password': user[3],
                'role': user[4],
                'status': user[5]
            })
        
        return jsonify({
            'message': f'Found {len(users)} users in database',
            'users': user_list
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/create-tables')
def create_tables():
    try:
        success = create_course_registrations_table()
        if success:
            return jsonify({'message': 'Tables created successfully'}), 200
        else:
            return jsonify({'error': 'Failed to create tables'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/test-db', methods=['GET'])
def test_db():
    try:
        # Create course registrations table if it doesn't exist
        create_course_registrations_table()
        
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM bootcamp_enrollments")
            bootcamp_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM course_registrations")
            course_count = cursor.fetchone()[0]
            cursor.close()
            connection.close()
            return jsonify({
                'message': f'Database connected. Bootcamp enrollments: {bootcamp_count}, Course registrations: {course_count}'
            }), 200
        else:
            return jsonify({'error': 'Database connection failed'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin/sessions', methods=['POST'])
def add_session():
    try:
        print(f"Session form data: {dict(request.form)}")
        
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO sessions (title, instructor, session_date, session_time, description, duration, zoom_link, meeting_id, passcode, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('title') or '',
            request.form.get('instructor') or '',
            request.form.get('date') if request.form.get('date') else None,
            request.form.get('time') if request.form.get('time') else None,
            request.form.get('description') or '',
            request.form.get('duration') or '',
            request.form.get('zoom_link') or '',
            request.form.get('meeting_id') or '',
            request.form.get('passcode') or '',
            request.form.get('status') or 'Scheduled'
        )
        
        print(f"Inserting values: {values}")
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Session added successfully'}), 200
    except mysql.connector.Error as db_err:
        print(f"Database error: {db_err}")
        return jsonify({'error': f'Database error: {str(db_err)}'}), 500
    except Exception as e:
        print(f"General error: {str(e)}")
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

@app.route('/admin/recordings', methods=['POST'])
def add_recording():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO recordings (title, course, recording_date, duration, video_url, description, thumbnail_url, topics_covered, quality, views)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('title'),
            request.form.get('course'),
            request.form.get('date'),
            request.form.get('duration'),
            request.form.get('video_url'),
            request.form.get('description'),
            request.form.get('thumbnail_url'),
            request.form.get('topics_covered'),
            request.form.get('quality'),
            int(request.form.get('views', 0))
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Recording added successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/admin/assessments', methods=['POST'])
def add_assessment():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO assessments (name, course, type, due_date, github_url, document_url, instructions, total_marks, passing_marks, rubric, estimated_time, difficulty_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('name'),
            request.form.get('course'),
            request.form.get('type'),
            request.form.get('due_date'),
            request.form.get('github_url'),
            request.form.get('document_url'),
            request.form.get('instructions'),
            int(request.form.get('total_marks', 100)),
            int(request.form.get('passing_marks', 60)),
            request.form.get('rubric'),
            request.form.get('estimated_time'),
            request.form.get('difficulty_level')
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Assessment added successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/admin/attendance', methods=['POST'])
def add_attendance():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO attendance (student_name, course, session_name, attendance_date, status, student_email, join_time, leave_time, participation_score, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('student_name'),
            request.form.get('course'),
            request.form.get('session_name'),
            request.form.get('date'),
            request.form.get('status'),
            request.form.get('student_email'),
            request.form.get('join_time'),
            request.form.get('leave_time'),
            int(request.form.get('participation_score', 0)),
            request.form.get('notes')
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Attendance added successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/admin/certifications', methods=['POST'])
def add_certification():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        insert_query = """
        INSERT INTO certifications (name, course, status, progress, requirements, certificate_url, issued_date, expiry_date, badge_url)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            request.form.get('name'),
            request.form.get('course'),
            request.form.get('status'),
            int(request.form.get('progress', 0)),
            request.form.get('requirements'),
            request.form.get('certificate_url'),
            request.form.get('issued_date'),
            request.form.get('expiry_date'),
            request.form.get('badge_url')
        )
        
        cursor.execute(insert_query, values)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Certification added successfully'}), 200
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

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

@app.route('/sessions', methods=['GET'])
def get_sessions():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("""
            SELECT id, title, instructor, session_date, session_time, description, duration, zoom_link, meeting_id, passcode, status 
            FROM sessions 
            ORDER BY session_date ASC, session_time ASC
        """)
        sessions = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        session_list = []
        for session in sessions:
            session_list.append({
                'id': session[0],
                'title': session[1],
                'instructor': session[2],
                'date': str(session[3]),
                'time': str(session[4]),
                'description': session[5],
                'duration': session[6],
                'zoom_link': session[7],
                'meeting_id': session[8],
                'passcode': session[9],
                'status': session[10]
            })
        
        return jsonify({'sessions': session_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/create-sessions-table', methods=['GET'])
def create_sessions_table():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        
        # Create sessions table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS sessions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255),
            instructor VARCHAR(255),
            session_date DATE,
            session_time TIME,
            description TEXT,
            duration VARCHAR(100),
            zoom_link TEXT,
            meeting_id VARCHAR(100),
            passcode VARCHAR(100),
            status VARCHAR(50) DEFAULT 'Scheduled',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        
        cursor.execute(create_table_query)
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Sessions table created successfully'}), 200
        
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

@app.route('/recordings', methods=['GET'])
def get_recordings():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM recordings ORDER BY recording_date DESC")
        recordings = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        recording_list = []
        for recording in recordings:
            recording_list.append({
                'id': recording[0],
                'title': recording[1],
                'course': recording[2],
                'recording_date': str(recording[3]),
                'duration': recording[4],
                'video_url': recording[5],
                'description': recording[6],
                'thumbnail_url': recording[7],
                'topics_covered': recording[8],
                'quality': recording[9],
                'views': recording[10]
            })
        
        return jsonify({'recordings': recording_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/assessments', methods=['GET'])
def get_assessments():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM assessments ORDER BY due_date DESC")
        assessments = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        assessment_list = []
        for assessment in assessments:
            assessment_list.append({
                'id': assessment[0],
                'name': assessment[1],
                'course': assessment[2],
                'type': assessment[3],
                'due_date': str(assessment[4]),
                'github_url': assessment[5],
                'document_url': assessment[6],
                'instructions': assessment[7],
                'total_marks': assessment[8],
                'passing_marks': assessment[9],
                'rubric': assessment[10],
                'estimated_time': assessment[11],
                'difficulty_level': assessment[12]
            })
        
        return jsonify({'assessments': assessment_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/attendance', methods=['GET'])
def get_attendance():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM attendance ORDER BY attendance_date DESC")
        attendance = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        attendance_list = []
        for record in attendance:
            attendance_list.append({
                'id': record[0],
                'student_name': record[1],
                'course': record[2],
                'session_name': record[3],
                'attendance_date': str(record[4]),
                'status': record[5],
                'student_email': record[6],
                'join_time': str(record[7]),
                'leave_time': str(record[8]),
                'participation_score': record[9],
                'notes': record[10]
            })
        
        return jsonify({'attendance': attendance_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/certifications', methods=['GET'])
def get_certifications():
    try:
        connection = get_db_connection()
        if not connection:
            return jsonify({'error': 'Database connection failed'}), 500
        
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM certifications ORDER BY created_at DESC")
        certifications = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        certification_list = []
        for cert in certifications:
            certification_list.append({
                'id': cert[0],
                'name': cert[1],
                'course': cert[2],
                'status': cert[3],
                'progress': cert[4],
                'requirements': cert[5],
                'certificate_url': cert[6],
                'issued_date': str(cert[7]),
                'expiry_date': str(cert[8]),
                'badge_url': cert[9]
            })
        
        return jsonify({'certifications': certification_list}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    # Create tables on startup
    create_course_registrations_table()
    create_users_table()
    app.run(debug=True, port=5000)