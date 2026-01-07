# Materials Not Visible in Dashboard - Troubleshooting Guide

## Issue Description
Materials added through the admin panel are not appearing in the dashboard's respective sections.

## Root Causes & Solutions

### 1. Database Tables Missing
**Problem**: Required database tables don't exist
**Solution**: Run the table creation script

```bash
cd "c:\xampp\htdocs\learnplf\learn 2\learn"
python create_tables.py
```

### 2. Backend Server Not Running
**Problem**: Flask server is not running to serve data
**Solution**: Start the backend server

```bash
cd "c:\xampp\htdocs\learnplf\learn 2\learn"
python bootcamp_server.py
```

The server should start on `http://localhost:5000`

### 3. Database Connection Issues
**Problem**: MySQL database is not running or configured incorrectly
**Solution**: 
- Start XAMPP Control Panel
- Start Apache and MySQL services
- Create database if it doesn't exist:
  ```sql
  CREATE DATABASE ruralithub_learning;
  ```

### 4. Frontend Not Loading Data
**Problem**: Dashboard not fetching data from backend
**Solution**: The platform.html has been updated with proper data loading functions

### 5. CORS Issues
**Problem**: Browser blocking requests between frontend and backend
**Solution**: The server already has CORS enabled with `flask_cors`

## Step-by-Step Fix Process

### Step 1: Verify XAMPP is Running
1. Open XAMPP Control Panel
2. Start Apache and MySQL
3. Click "Admin" next to MySQL to open phpMyAdmin
4. Create database `ruralithub_learning` if it doesn't exist

### Step 2: Create Database Tables
```bash
python create_tables.py
```

### Step 3: Test Database Connection
```bash
python test_database.py
```

### Step 4: Start Backend Server
```bash
python bootcamp_server.py
```

### Step 5: Test API Endpoints
Open browser and test these URLs:
- `http://localhost:5000/` (should show server status)
- `http://localhost:5000/materials` (should show materials data)
- `http://localhost:5000/dashboard-data` (should show dashboard data)

### Step 6: Access Platform
1. Open `platform.html` in browser
2. Sign in with admin credentials
3. Go to Admin Panel → Materials tab
4. Add a test material
5. Check Dashboard → Materials section

## Testing the Fix

### Add Test Material via Admin Panel:
1. **Material Name**: "Test Python Guide"
2. **Course**: "Python Programming"
3. **Type**: "PDF"
4. **File URL**: "https://docs.python.org/3/tutorial/"
5. **Description**: "Test material for verification"
6. **Difficulty Level**: "Beginner"

### Verify in Dashboard:
1. Go to Dashboard view
2. Check "Materials" section
3. Material should appear immediately
4. Click "Study Material" in sidebar
5. Material should appear in the materials list

## Common Error Messages & Solutions

### "Database connection failed"
- Check if MySQL is running in XAMPP
- Verify database name is `ruralithub_learning`
- Check database credentials in `bootcamp_server.py`

### "Loading materials..." (stuck)
- Check if backend server is running on port 5000
- Check browser console for CORS errors
- Verify API endpoint `/materials` returns data

### "No materials added yet"
- Materials table might be empty
- Run `test_database.py` to add sample data
- Check if materials were actually saved in database

## Database Schema Verification

Run this SQL in phpMyAdmin to verify tables exist:
```sql
SHOW TABLES;
DESCRIBE materials;
SELECT * FROM materials;
```

## Files Modified/Created

1. **create_tables.py** - Creates all required database tables
2. **test_database.py** - Tests connection and adds sample data
3. **platform.html** - Updated with proper data loading functions
4. **bootcamp_server.py** - Already has required API endpoints

## Success Indicators

✅ Backend server runs without errors
✅ Database tables exist and have data
✅ API endpoints return JSON data
✅ Materials appear in dashboard immediately after adding
✅ Materials are clickable and open in new tabs
✅ Dashboard sections update in real-time

## Still Having Issues?

1. Check browser console (F12) for JavaScript errors
2. Check server terminal for Python errors
3. Verify database has data: `SELECT * FROM materials;`
4. Test API directly: `http://localhost:5000/materials`
5. Clear browser cache and reload platform.html