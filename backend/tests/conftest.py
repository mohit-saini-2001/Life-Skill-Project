import pytest
import tempfile
import os
from datetime import datetime
from flask import Flask
from backend.models import db , User, StudentProfile, Category, Task, AlarmPriority, AlarmSnoozeEnum, Module, UserRoleEnum
from werkzeug.security import generate_password_hash

@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()
    app = Flask(__name__)
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False,
        'SECRET_KEY': 'test-secret-key',
        'JWT_SECRET_KEY': 'test-jwt-secret-key',
        'JWT_COOKIE_SECURE': False,
        'JWT_COOKIE_CSRF_PROTECT': False,
        'JWT_ACCESS_TOKEN_EXPIRES': 3600,
        'JWT_TOKEN_LOCATION': ["cookies"]
    })

    from extensions import db, jwt, cors, migrate
    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, supports_credentials=True, resources={r"/*": {"origins": "*"}})
    migrate.init_app(app, db)

    # Register blueprints
    from routes import api_bp
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

    os.close(db_fd)
    os.unlink(db_path)

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def sample_student(app):
    with app.app_context():
        student = User(
            fname="John",
            lname="Doe",
            email="john.doe@example.com",
            password=generate_password_hash("password123"),
            DOB=datetime.strptime("2010-01-01", "%Y-%m-%d"),
            gender="M",
            mobile="1234567890",
            country_code="+1",
            role=UserRoleEnum.STUDENT
        )
        db.session.add(student)
        db.session.commit()
        # Optionally, create a StudentProfile
        student_profile = StudentProfile(
            user_id=student.id,
            grade=10,
            school="Test School"
        )
        db.session.add(student_profile)
        db.session.commit()
        return student.email, student.password, student_profile.id, student.id, student_profile.grade, student_profile.school, student.DOB, student.gender, student.mobile, student.country_code, student.role

@pytest.fixture
def sample_parent(app):
    with app.app_context():
        parent = User(
            fname="Jane",
            lname="Doe",
            email="jane.doe@example.com",
            password=generate_password_hash("password123"),
            DOB=datetime.strptime("1980-01-01", "%Y-%m-%d"),
            gender="F",
            mobile="1234567890",
            country_code="+1",
            role=UserRoleEnum.PARENT
        )
        db.session.add(parent)
        db.session.commit()
        return parent.email, parent.password, parent.id, parent.DOB, parent.gender, parent.mobile, parent.country_code, parent.role

@pytest.fixture
def sample_category(app):
    with app.app_context():
        category = Category(
            name="Test Category",
            logo="test_logo.png",
            color="#FF0000"
        )
        db.session.add(category)
        db.session.commit()
        return category.id, category.name, category.logo, category.color

@pytest.fixture
def sample_task(app, sample_student, sample_category):
    from datetime import date, time
    with app.app_context():
        task = Task(
            user_id=sample_student[3],
            name="Test Task",
            time=time(9, 0, 0),
            start_date=date.today(),
            snooze=AlarmSnoozeEnum.NO_SNOOZE,
            notes="Test notes",
            days_of_week=[1, 1, 1, 1, 1, 0, 0],  # Monday to Friday
            is_active=True,
            category_id=sample_category[0],
            priority=AlarmPriority.medium
        )
        db.session.add(task)
        db.session.commit()
        return task.id, task.user_id, task.name, task.time, task.start_date, task.snooze, task.notes, task.days_of_week, task.is_active, task.category_id, task.priority

@pytest.fixture
def sample_module(app):
    with app.app_context():
        module = Module(
            name="Test Module",
            category="Life Skills",
            age_group=10,
            objectives=["Objective 1", "Objective 2"],
            certification=False
        )
        db.session.add(module)
        db.session.commit()
        return module.id, module.name, module.category, module.age_group, module.objectives, module.certification

@pytest.fixture
def auth_headers_student(client, sample_student):
    response = client.post('/auth/login', json={
        'email': sample_student[0],
        'password': 'password123',
        'role': 'student'
    })
    return {'Cookie': response.headers.get('Set-Cookie', '')}

@pytest.fixture
def auth_headers_parent(client, sample_parent):
    response = client.post('/auth/login', json={
        'email': sample_parent[0],
        'password': 'password123',
        'role': 'parent'
    })
    return {'Cookie': response.headers.get('Set-Cookie', '')}