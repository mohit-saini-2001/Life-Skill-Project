from flask import Blueprint
from flask_restful import Api
from  backend.learning_modules.resources import (
    UserModule, 
    ModuleSearch
)

learning_modules_bp = Blueprint('learning_modules_api', __name__)
learning_modules_api = Api(learning_modules_bp)

student_home_bp = Blueprint('student_home', __name__)
student_home_api = Api(student_home_bp)


learning_modules_api.add_resource(UserModule, '/student/<int:id>')
learning_modules_api.add_resource(ModuleSearch, '/modules')