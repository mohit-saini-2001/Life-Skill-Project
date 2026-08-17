from flask import Blueprint
from flask_restful import Api
from backend.student_dashboard.resources import StudentDashboard, StudentTasks, NewStudentTask,StudentMoodEndpoint, StudentNotes, CategoryResource 


student_home_bp = Blueprint('student_home', __name__)
student_home_api = Api(student_home_bp)

student_home_api.add_resource(StudentDashboard,'/dashboard/<int:student_id>/')
student_home_api.add_resource(StudentTasks, '/dashboard/tasks/<int:task_id>/')
student_home_api.add_resource(NewStudentTask,'/dashboard/tasks/<int:student_id>/')
student_home_api.add_resource(StudentMoodEndpoint, '/dashboard/<int:student_id>/mood/')
student_home_api.add_resource(StudentNotes, '/students/<int:student_id>/notes')
student_home_api.add_resource(CategoryResource, '/categories/<int:student_id>')
