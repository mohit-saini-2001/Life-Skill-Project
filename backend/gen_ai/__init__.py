from flask import Blueprint
from flask_restful import Api
from backend.gen_ai.resources import GenerateLessonSummary, RecommendYoutube

gen_ai_bp = Blueprint('gen_ai', __name__)
gen_ai_api = Api(gen_ai_bp)

gen_ai_api.add_resource(GenerateLessonSummary, '/lesson/summary')
gen_ai_api.add_resource(RecommendYoutube, '/recommend/youtube')