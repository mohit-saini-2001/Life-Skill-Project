from flask import Blueprint
from flask_restful import Api
from  backend.authorization.resources import LoginApi, SignupApi, RefreshApi, LogoutApi

auth_bp = Blueprint("auth", __name__)
auth_api = Api(auth_bp)

# Register API endpoints
auth_api.add_resource(LoginApi, '/login')
auth_api.add_resource(SignupApi, '/signup')
auth_api.add_resource(RefreshApi, '/refresh')
auth_api.add_resource(LogoutApi, '/logout')
