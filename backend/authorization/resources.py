from flask import request, jsonify, make_response
from flask_restful import Resource
from flask_jwt_extended import create_access_token, create_refresh_token, get_jwt_identity
from backend.utils import verify_user, add_user
from datetime import timedelta

class LoginApi(Resource):
    def post(self):
        try:
            data = request.get_json() or {}
            
            if not data.get('email') or not data.get('password'):
                return {"message": "Email and password are required"}, 400
                
            email = data["email"]
            password = data["password"]
            
            verification = verify_user(email, password)
            
            if not verification or not verification.get('verified'):
                return {"message": "Invalid email or password"}, 401
            
            user = verification.get('user')
            if not user:
                return {"message": "User not found"}, 401
                
            access_token = create_access_token(
                identity=str(user.id), 
                expires_delta=timedelta(minutes=30)
            )
            refresh_token = create_refresh_token(
                identity=str(user.id), 
                expires_delta=timedelta(days=2)
            )
            
            response_data = {
    "message": "Login successful",
    "user": {
        "id": user.id,
        "email": user.email,
        "fname": user.fname,
        "lname": user.lname,
        "role": user.role.value if hasattr(user, 'role') and user.role else None
    }
}

            response = make_response(jsonify(response_data))
            
            response.set_cookie(
                "access_token_cookie", 
                access_token, 
                domain="localhost", 
                samesite="Strict", 
                httponly=True,
                secure=True
            )
            response.set_cookie(
                "refresh_token_cookie", 
                refresh_token, 
                domain="localhost", 
                samesite="Strict", 
                httponly=True,
                secure=True
            )
            
            return response
            
        except Exception as e:
            return {"message": f"Error occurred: {str(e)}"}, 500

class SignupApi(Resource):
    def post(self):
        try:
            data = request.get_json() or {}
            return add_user(data)
        except Exception as e:
            return {"message": f"Error occurred: {str(e)}"}, 500

class RefreshApi(Resource):
    def post(self):
        try:
            current_user = get_jwt_identity()

            new_access_token = create_access_token(identity=current_user, expires_delta=timedelta(minutes=30))
            response = make_response(jsonify({"message" : "access token refreshed"}))
            response.set_cookie("access_token_cookie", new_access_token,httponly=True,secure=True,samesite="Strict",domain='localhost')
            return response
        except Exception as e:
            return {"error": str(e)}, 400

class LogoutApi(Resource):
    def post(self):
        response = make_response(jsonify({"message": "Logged out successfully"}))
        response.delete_cookie("access_token_cookie", domain="localhost")
        response.delete_cookie("refresh_token_cookie", domain="localhost")
        return response
