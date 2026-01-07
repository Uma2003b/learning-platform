import mysql.connector

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'ruralithub_learning'
}

def create_all_tables():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Create materials table
        materials_table = """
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
        """
        
        # Create sessions table
        sessions_table = """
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
        """
        
        # Create recordings table
        recordings_table = """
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
        """
        
        # Create assessments table
        assessments_table = """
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
        """
        
        # Create attendance table
        attendance_table = """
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
        """
        
        # Create certifications table
        certifications_table = """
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
        
        # Execute all table creation queries
        tables = [
            ('materials', materials_table),
            ('sessions', sessions_table),
            ('recordings', recordings_table),
            ('assessments', assessments_table),
            ('attendance', attendance_table),
            ('certifications', certifications_table)
        ]
        
        for table_name, query in tables:
            cursor.execute(query)
            print(f"✓ {table_name} table created successfully")
        
        connection.commit()
        cursor.close()
        connection.close()
        
        print("\n🎉 All tables created successfully!")
        return True
        
    except mysql.connector.Error as err:
        print(f"❌ Database error: {err}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    create_all_tables()