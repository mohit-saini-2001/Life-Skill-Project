from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow
from flask_admin import Admin
import redis

db = SQLAlchemy()
jwt = JWTManager()
cors = CORS()
migrate = Migrate()
ma = Marshmallow()

admin = Admin(name="LifeSkillsAdmin", template_mode="bootstrap3")

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)
