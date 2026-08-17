from flask import Blueprint
from flask_restful import Api
from backend.parent_dashboard.resources import ParentDashboard, TasksApprovement, LinkStudentAccount, UnlinkStudentAccount

parent_home_bp = Blueprint('parent_home', __name__)
parent_home_api = Api(parent_home_bp)

parent_home_api.add_resource(ParentDashboard,'/dashboard/<int:parent_id>/')
parent_home_api.add_resource(TasksApprovement,'/dashboard/tasks/<int:task_id>/approve/')
parent_home_api.add_resource(LinkStudentAccount, '/dashboard/<int:parent_id>/link/students')
parent_home_api.add_resource(UnlinkStudentAccount, '/dashboard/<int:parent_id>/unlink/students')