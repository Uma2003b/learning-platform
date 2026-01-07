# PythonAnywhere Deployment Guide

## Step 1: Create PythonAnywhere Account
1. Go to https://www.pythonanywhere.com/
2. Sign up for a free account (or upgrade for better features)
3. Note your username - you'll need it throughout this process

## Step 2: Set Up MySQL Database
1. Go to your PythonAnywhere Dashboard
2. Click on "Databases" tab
3. Create a new MySQL database:
   - Database name: `yourusername$ruralithub_learning`
   - Set a password for MySQL
4. Note down:
   - Database host: `yourusername.mysql.pythonanywhere-services.com`
   - Database name: `yourusername$ruralithub_learning`
   - Username: `yourusername`
   - Password: (the one you just set)

## Step 3: Upload Your Files
1. Go to "Files" tab in PythonAnywhere dashboard
2. Navigate to `/home/yourusername/mysite/` (or create this directory)
3. Upload all your files:
   - `app.py`
   - `requirements.txt`
   - `index.html`
   - `platform.html`
   - `sign_in.html`
   - `register.html`
   - All CSS files in `static/` folder
   - All image files in `static/images/` folder
   - `config.js`

## Step 4: Update Configuration
1. Edit `app.py` and update the database configuration:
   ```python
   DB_CONFIG = {
       'host': 'yourusername.mysql.pythonanywhere-services.com',
       'user': 'yourusername',
       'password': 'your_mysql_password',
       'database': 'yourusername$ruralithub_learning'
   }
   ```

2. Edit `platform.html` and update the API URL:
   ```javascript
   const apiUrl = 'https://yourusername.pythonanywhere.com';
   ```

3. Update all other HTML files that make API calls with the new URL.

## Step 5: Install Dependencies
1. Go to "Consoles" tab
2. Start a new Bash console
3. Navigate to your project directory:
   ```bash
   cd /home/yourusername/mysite
   ```
4. Install requirements:
   ```bash
   pip3.10 install --user -r requirements.txt
   ```

## Step 6: Set Up Web App
1. Go to "Web" tab in dashboard
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select Python 3.10
5. Set source code directory: `/home/yourusername/mysite`
6. Set working directory: `/home/yourusername/mysite`

## Step 7: Configure WSGI File
1. In the Web tab, click on the WSGI configuration file link
2. Replace the contents with:
   ```python
   import sys
   import os

   # Add your project directory to sys.path
   project_home = '/home/yourusername/mysite'
   if project_home not in sys.path:
       sys.path = [project_home] + sys.path

   from app import app as application

   if __name__ == '__main__':
       application.run()
   ```

## Step 8: Set Up Static Files
1. In the Web tab, scroll to "Static files" section
2. Add static file mapping:
   - URL: `/static/`
   - Directory: `/home/yourusername/mysite/static/`

## Step 9: Initialize Database
1. Go to Consoles and start a new Python console
2. Run the following commands:
   ```python
   import sys
   sys.path.append('/home/yourusername/mysite')
   from app import create_all_tables
   create_all_tables()
   ```

## Step 10: Create Admin User
1. In the same Python console, create an admin user:
   ```python
   import mysql.connector
   from app import DB_CONFIG

   connection = mysql.connector.connect(**DB_CONFIG)
   cursor = connection.cursor()

   # Insert admin user
   insert_query = """
   INSERT INTO users (full_name, email, password, phone, role, education_level, 
                     experience_level, country, timezone, learning_goal, status)
   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
   """

   values = (
       'Admin User',
       'admin@yoursite.com',
       'admin123',
       '1234567890',
       'Admin',
       'Masters',
       '5+ years',
       'India',
       'UTC+5:30',
       'Platform Administration',
       'approved'
   )

   cursor.execute(insert_query, values)
   connection.commit()
   cursor.close()
   connection.close()
   print("Admin user created successfully!")
   ```

## Step 11: Test Your Application
1. Go back to Web tab and click "Reload yourusername.pythonanywhere.com"
2. Visit your site: `https://yourusername.pythonanywhere.com`
3. Test all functionality:
   - Registration
   - Login
   - Admin panel
   - Adding materials
   - Dashboard display

## Step 12: Update All API Calls
Update these files to use your PythonAnywhere URL:

### In `platform.html`:
Replace all instances of `http://localhost:5000` with `https://yourusername.pythonanywhere.com`

### In `sign_in.html`:
```javascript
fetch('https://yourusername.pythonanywhere.com/sign-in', {
```

### In `register.html`:
```javascript
fetch('https://yourusername.pythonanywhere.com/register', {
```

## Troubleshooting

### Database Connection Issues:
- Check MySQL credentials in `app.py`
- Ensure database exists in PythonAnywhere MySQL console
- Verify tables are created

### Static Files Not Loading:
- Check static files mapping in Web tab
- Ensure files are uploaded to correct directory
- Check file permissions

### API Errors:
- Check error logs in Web tab
- Verify WSGI configuration
- Check Python console for import errors

### CORS Issues:
- Ensure Flask-CORS is installed
- Check CORS configuration in `app.py`

## Final Checklist
- [ ] Database created and configured
- [ ] All files uploaded
- [ ] Dependencies installed
- [ ] WSGI file configured
- [ ] Static files mapped
- [ ] Database tables created
- [ ] Admin user created
- [ ] All API URLs updated
- [ ] Application tested and working

## Your Live URLs:
- Main Site: `https://yourusername.pythonanywhere.com`
- Admin Login: Use email: `admin@yoursite.com`, password: `admin123`

## Sharing with Students:
Send them the URL: `https://yourusername.pythonanywhere.com`
They can register and start using the platform immediately!