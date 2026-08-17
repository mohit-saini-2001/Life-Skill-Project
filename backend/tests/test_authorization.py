import json
from backend.models import User

class TestLoginApi:
    def test_login_success_student(self, client, sample_student):
        response = client.post('/auth/login', json={
            'email': sample_student[0],
            'password': 'password123',
        })
        assert response.status_code == 200

    def test_login_invalid_credentials(self, client, sample_student):
        response = client.post('/auth/login', json={
            'email': sample_student[0],
            'password': 'wrongpassword',
        })
        assert response.status_code == 401
        data = json.loads(response.data)
        assert data['message'] == 'Invalid email or password'

    def test_login_nonexistent_user(self, client):
        response = client.post('/auth/login', json={
            'email': 'noone@example.com',
            'password': 'password123',
        })
        assert response.status_code == 500

    def test_login_missing_data(self, client):
        response = client.post('/auth/login', json={})
        assert response.status_code == 500

class TestSignupApi:
    def test_signup_success_student(self, client, app):
        signup_data = {
            'fname': 'Alice',
            'lname': 'Smith',
            'email': 'alice.smith@example.com',
            'country_code': '+91',
            'password': 'password123',
            'grade': 9,
            'DOB': '2011-05-15',
            'school': 'Test School',
            'gender': 'F',
            'mobile': '9876543210',
            'role': 'student'
        }
        response = client.post('/auth/signup', json=signup_data)
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['message'] == 'User registered successfully.'
        with app.app_context():
            user = User.query.filter_by(email='alice.smith@example.com').first()
            assert user is not None

    def test_signup_duplicate_email(self, client, app, sample_student):
        with app.app_context():
            student = User.query.filter_by(email='john.doe@example.com').first()
            signup_data = {
                'fname': 'Bob',
                'lname': 'Johnson',
                'email': student.email,
                'password': 'password123',
                'grade': 8,
                'DOB': '2012-03-20',
                'school': 'Test School',
                'gender': 'M',
                'mobile': '5555555555',
                'role': 'student'
            }
        response = client.post('/auth/signup', json=signup_data)
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'already exists' in data['message']

    def test_signup_invalid_role(self, client):
        signup_data = {
            'fname': 'Test',
            'lname': 'User',
            'email': 'test@example.com',
            'password': 'password123',
            'country_code': '+91',
            'grade': 9,
            'DOB': '2011-05-15',
            'school': 'Test School',
            'gender': 'F',
            'mobile': '9876543210',
            'role': 'invalid_role'
        }
        response = client.post('/auth/signup', json=signup_data)
        assert response.status_code == 500
        data = json.loads(response.data)
        assert data['message'] == "Error occurred: 'invalid_role' is not a valid UserRoleEnum"

    def test_signup_missing_required_fields(self, client):
        signup_data = {
            'fname': 'Test',
            'email': 'test@example.com',
            'password': 'password123',
            'role': 'student'
            # Missing required fields like lname, grade, DOB, etc.
        }
        response = client.post('/auth/signup', json=signup_data)
        assert response.status_code == 500

    def test_signup_invalid_date_format(self, client):
        signup_data = {
            'fname': 'Test',
            'lname': 'User',
            'email': 'test@example.com',
            'password': 'password123',
            'grade': 10,
            'DOB': 'invalid-date',  # Invalid date format
            'school': 'Test School',
            'gender': 'M',
            'mobile': '1234567890',
            'role': 'student'
        }
        response = client.post('/auth/signup', json=signup_data)
        assert response.status_code == 500
        data = json.loads(response.data)
        assert data['message'] == "Error occurred: time data 'invalid-date' does not match format '%Y-%m-%d'"