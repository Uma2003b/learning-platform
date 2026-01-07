# Quick Deployment Checklist

## Before You Start
- [ ] Have PythonAnywhere account ready
- [ ] Know your PythonAnywhere username
- [ ] All files are ready in your local project

## PythonAnywhere Setup (5 minutes)
1. [ ] Create MySQL database in PythonAnywhere
2. [ ] Note down database credentials
3. [ ] Run `python update_urls.py` and enter your username
4. [ ] Update MySQL password in `app.py`

## File Upload (3 minutes)
1. [ ] Upload all files to `/home/yourusername/mysite/`
2. [ ] Ensure folder structure is correct:
   ```
   /home/yourusername/mysite/
   ├── app.py
   ├── requirements.txt
   ├── index.html
   ├── platform.html
   ├── sign_in.html
   ├── register.html
   └── static/
       ├── styles.css
       ├── custom.css
       └── images/
   ```

## Web App Configuration (2 minutes)
1. [ ] Create new web app (Manual configuration, Python 3.10)
2. [ ] Set source code: `/home/yourusername/mysite`
3. [ ] Update WSGI file with provided code
4. [ ] Add static files mapping: `/static/` → `/home/yourusername/mysite/static/`

## Database Setup (2 minutes)
1. [ ] Install dependencies: `pip3.10 install --user -r requirements.txt`
2. [ ] Run in Python console:
   ```python
   import sys
   sys.path.append('/home/yourusername/mysite')
   from app import create_all_tables
   create_all_tables()
   ```

## Create Admin User (1 minute)
```python
import mysql.connector
from app import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)
cursor = connection.cursor()

insert_query = """
INSERT INTO users (full_name, email, password, phone, role, education_level, 
                 experience_level, country, timezone, learning_goal, status)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

values = ('Admin User', 'admin@yoursite.com', 'admin123', '1234567890', 'Admin', 
         'Masters', '5+ years', 'India', 'UTC+5:30', 'Platform Administration', 'approved')

cursor.execute(insert_query, values)
connection.commit()
cursor.close()
connection.close()
```

## Final Steps (1 minute)
1. [ ] Reload web app
2. [ ] Test site: `https://yourusername.pythonanywhere.com`
3. [ ] Login with admin credentials
4. [ ] Add test material in admin panel
5. [ ] Verify it appears in dashboard

## Share with Students
✅ Send them: `https://yourusername.pythonanywhere.com`
✅ They can register and start learning!

## Admin Credentials
- Email: `admin@yoursite.com`
- Password: `admin123`
- Role: `Admin`

Total Time: ~15 minutes