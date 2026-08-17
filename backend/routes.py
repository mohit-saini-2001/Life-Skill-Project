from flask import Blueprint
from backend.authorization import auth_bp
from backend.student_dashboard import student_home_bp
from backend.parent_dashboard import parent_home_bp
from backend.learning_modules import learning_modules_bp
from backend.admin_pages import admin_auth_bp
from backend.gen_ai import gen_ai_bp

api_bp = Blueprint("api", __name__)
# Register all Blueprints
api_bp.register_blueprint(auth_bp, url_prefix="/auth")
api_bp.register_blueprint(student_home_bp, url_prefix="/student")
api_bp.register_blueprint(parent_home_bp, url_prefix="/parent")
api_bp.register_blueprint(learning_modules_bp, url_prefix="/learning-modules")
api_bp.register_blueprint(admin_auth_bp, url_prefix="/admin")
api_bp.register_blueprint(gen_ai_bp, url_prefix="/genai")
