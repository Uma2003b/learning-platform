import mysql.connector
from datetime import datetime, date

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'ruralithub_learning'
}

def test_and_add_sample_data():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("✅ Database connection successful!")
        
        # Check if materials table exists and has data
        cursor.execute("SELECT COUNT(*) FROM materials")
        material_count = cursor.fetchone()[0]
        print(f"📚 Current materials in database: {material_count}")
        
        # Add sample materials if none exist
        if material_count == 0:
            print("📝 Adding sample materials...")
            
            sample_materials = [
                {
                    'name': 'Python Basics PDF Guide',
                    'course': 'Python Programming',
                    'type': 'PDF',
                    'file_url': 'https://docs.python.org/3/tutorial/index.html',
                    'description': 'Complete Python tutorial for beginners covering all basic concepts.',
                    'file_size': '2.5 MB',
                    'tags': 'python, programming, basics, tutorial',
                    'difficulty_level': 'Beginner'
                },
                {
                    'name': 'Machine Learning Video Course',
                    'course': 'Machine Learning',
                    'type': 'Video',
                    'file_url': 'https://www.youtube.com/watch?v=aircAruvnKk',
                    'description': 'Introduction to neural networks and deep learning concepts.',
                    'file_size': '1.2 GB',
                    'tags': 'machine learning, AI, neural networks',
                    'difficulty_level': 'Intermediate'
                },
                {
                    'name': 'JavaScript Code Examples',
                    'course': 'Web Development',
                    'type': 'Code',
                    'file_url': 'https://github.com/javascript-tutorial/en.javascript.info',
                    'description': 'Comprehensive JavaScript code examples and exercises.',
                    'file_size': '500 KB',
                    'tags': 'javascript, web development, examples',
                    'difficulty_level': 'Beginner'
                }
            ]
            
            insert_query = """
            INSERT INTO materials (name, course, type, file_url, description, file_size, tags, difficulty_level)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            for material in sample_materials:
                values = (
                    material['name'],
                    material['course'],
                    material['type'],
                    material['file_url'],
                    material['description'],
                    material['file_size'],
                    material['tags'],
                    material['difficulty_level']
                )
                cursor.execute(insert_query, values)
                print(f"  ✅ Added: {material['name']}")
            
            connection.commit()
            print("🎉 Sample materials added successfully!")
        
        # Check sessions table
        cursor.execute("SELECT COUNT(*) FROM sessions")
        session_count = cursor.fetchone()[0]
        print(f"📅 Current sessions in database: {session_count}")
        
        # Add sample session if none exist
        if session_count == 0:
            print("📝 Adding sample session...")
            
            session_query = """
            INSERT INTO sessions (title, instructor, session_date, session_time, description, duration, zoom_link, meeting_id, passcode, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            session_values = (
                'Introduction to Python Programming',
                'Dr. Sarah Johnson',
                date.today(),
                '14:00:00',
                'Learn the fundamentals of Python programming language.',
                '2 hours',
                'https://zoom.us/j/123456789',
                '123456789',
                'python123',
                'Scheduled'
            )
            
            cursor.execute(session_query, session_values)
            connection.commit()
            print("  ✅ Added sample session")
        
        cursor.close()
        connection.close()
        
        print("\n🎯 Database test completed successfully!")
        print("💡 Now try accessing the platform and check if materials appear in the dashboard.")
        
    except mysql.connector.Error as err:
        print(f"❌ Database error: {err}")
        print("💡 Make sure XAMPP MySQL is running and the database 'ruralithub_learning' exists.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_and_add_sample_data()