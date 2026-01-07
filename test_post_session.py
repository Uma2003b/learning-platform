import requests

url = 'http://127.0.0.1:5000/admin/sessions'
data = {
    'title': 'Test Session',
    'instructor': 'Alice',
    'date': '2026-01-08',
    'time': '10:00:00',
    'description': 'Testing session creation',
    'duration': '60 mins',
    'zoom_link': 'https://zoom.us/test',
    'meeting_id': '123456',
    'passcode': 'abc123',
    'status': 'Scheduled'
}

r = requests.post(url, data=data)
print('Status code:', r.status_code)
print('Response body:', r.text)