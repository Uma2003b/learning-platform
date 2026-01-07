import os
import re

def update_api_urls(username):
    """Update all API URLs from localhost to PythonAnywhere URL"""
    
    pythonanywhere_url = f"https://{username}.pythonanywhere.com"
    
    # Files to update
    files_to_update = [
        'platform.html',
        'sign_in.html', 
        'register.html',
        'index.html'
    ]
    
    # Pattern to match localhost URLs
    localhost_pattern = r'http://localhost:5000'
    
    for filename in files_to_update:
        if os.path.exists(filename):
            print(f"Updating {filename}...")
            
            # Read file content
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Replace localhost URLs with PythonAnywhere URL
            updated_content = re.sub(localhost_pattern, pythonanywhere_url, content)
            
            # Write updated content back
            with open(filename, 'w', encoding='utf-8') as file:
                file.write(updated_content)
            
            print(f"✅ Updated {filename}")
        else:
            print(f"❌ File {filename} not found")
    
    # Update app.py database configuration
    if os.path.exists('app.py'):
        print("Updating app.py database configuration...")
        
        with open('app.py', 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Update database configuration
        db_config_pattern = r"DB_CONFIG = \{[^}]+\}"
        new_db_config = f"""DB_CONFIG = {{
    'host': '{username}.mysql.pythonanywhere-services.com',
    'user': '{username}',
    'password': 'YOUR_MYSQL_PASSWORD',  # Update this with your actual password
    'database': '{username}$ruralithub_learning'
}}"""
        
        updated_content = re.sub(db_config_pattern, new_db_config, content, flags=re.DOTALL)
        
        with open('app.py', 'w', encoding='utf-8') as file:
            file.write(updated_content)
        
        print("✅ Updated app.py")
        print("⚠️  Don't forget to update the MySQL password in app.py!")
    
    print(f"\n🎉 All files updated for PythonAnywhere deployment!")
    print(f"📝 Your site will be available at: {pythonanywhere_url}")
    print(f"📝 Remember to update the MySQL password in app.py")

if __name__ == "__main__":
    username = input("Enter your PythonAnywhere username: ").strip()
    if username:
        update_api_urls(username)
    else:
        print("❌ Username is required!")