from backend.models import (
User, StudentProfile, Task, Lesson, Module, UserAnswer, UserRoleEnum, create_default_categories_for_user
)
from werkzeug.security import generate_password_hash, check_password_hash
from backend.extensions import db
from flask import current_app
from sqlalchemy.orm import joinedload
from sqlalchemy import and_, text
from datetime import datetime,timezone, timedelta
from statistics import mean
from backend.schemas import (
TaskSchema,LessonSchema, UserAnswerSchema
)
import re

def get_utc_today():
    return datetime.now(timezone.utc).date()

def verify_user(email, password):
    user = User.query.filter_by(email=email).first()
    
    if not user:
        return {"verified": False, "user": None}
    
    if user.role == UserRoleEnum.STUDENT:
        return {
            'verified': check_password_hash(user.password, password),
            'user': user,
        }
    if user.role == UserRoleEnum.PARENT:
        return {
            'verified': check_password_hash(user.password, password),
            'user': user,
        }

def add_user(data):
    if User.query.filter_by(email=data['email']).first():
        return {"message": f"Email {data['email']} already exists. Please login or use another email."}, 400

    try:
        new_user = User(
            fname=data['fname'],
            lname=data['lname'],
            email=data['email'],
            password=generate_password_hash(data['password']),
            DOB=datetime.strptime(data['DOB'], '%Y-%m-%d').date(),
            gender=data['gender'],
            country_code=data['country_code'],
            mobile=data['mobile'],
            role=UserRoleEnum(data['role']),
        )
        db.session.add(new_user)
        db.session.flush()

        create_default_categories_for_user(new_user)

        if new_user.role == UserRoleEnum.STUDENT:
            student_profile = StudentProfile(
                user_id=new_user.id,
                grade=data['grade'],
                school=data['school'],
            )
            db.session.add(student_profile)
            
        db.session.commit()
        return {"message": "User registered successfully."}, 200
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error during user registration: {str(e)}")
        return {"message": f"Error occurred: {str(e)}"}, 500

def get_user_tasks(user_id,date= None):
    if date is None:
        date=get_utc_today()
    elif isinstance(date, str):
        date = datetime.strptime(date, "%Y-%m-%d").date()
    current_app.logger.debug(f"user_id {user_id}")
    day_index = date.weekday()
    current_app.logger.debug(f"day_index: {day_index}")
    tasks = (
        db.session.query(Task).filter(
            and_(
                Task.user_id == user_id,
                Task.is_active == True,
                text(f"{day_index} IN (SELECT value FROM json_each({Task.days_of_week.expression}))")
            )
        )
    )
    for task in tasks:
        current_app.logger.debug(f"task: {task.name}")

    current_app.logger.debug(TaskSchema(many=True).dump(tasks))

    return TaskSchema(many=True).dump(tasks)

def get_user_modules(user_id):
    modules = db.session.query(Module).options(
        joinedload(Module.lessons).joinedload(Lesson.user_lesson_progress)
    ).all()

    results = []
    for module in modules:
        total_progressions = []
        user_lesson_times = []

        for lesson in module.lessons:
            for userlesson in lesson.user_lesson_progress:
                if userlesson.user_id == user_id and float(userlesson.progression) > 0:
                    total_progressions.append(float(userlesson.progression))
                    
                    if hasattr(userlesson, "created_at"):
                        user_lesson_times.append(userlesson.created_at)
                    

        avg_prog = round(mean(total_progressions), 2) if total_progressions else 0.0

        
        module_start = min(user_lesson_times) if user_lesson_times else None

       
        est_completion = None
        today = datetime.now().date()
        if module_start and avg_prog > 0:
            
            days_so_far = (today - module_start.date()).days
           
            estimated_total_days = int(days_so_far / (avg_prog / 100)) if avg_prog > 0 else 30
            est_completion_date = module_start.date() + timedelta(days=estimated_total_days)
            est_completion_str = est_completion_date.strftime("%b %d")
        elif module_start:
            
            est_completion_str = "N/A"
        else:
           
            est_completion_str = "N/A"

        module_start_str = module_start.strftime("%b %d") if module_start else "N/A"

        results.append({
            "id": module.id,
            "module_name": module.name,
            "category": module.category,
            "average_progression": avg_prog,
            "start_date": module_start_str,
            "est_completion": est_completion_str,
        })

    return results

def get_mood_today(user_id):
    from backend.models import UserMood
    from sqlalchemy import func, desc
    from datetime import datetime, timezone
    
    today = datetime.now(timezone.utc).date()
    mood = UserMood.query.filter(
        UserMood.user_id == user_id,
        func.date(UserMood.date) == today
    ).order_by(desc(UserMood.date)).first()
    
    return mood.mood.value if mood else None

def get_user_module_info(module_id,user_id):
    module = Lesson.query.filter_by(module_id=module_id).all()
    if not module:
        return {
            "message":f"There is no such module {module_id}"
        }
    lesson_data = LessonSchema(many=True).dump(module)
    for lesson in lesson_data:
        for question in lesson.get("lesson_questions", []):
            q_id = question["id"]
            user_answer = UserAnswer.query.filter_by(
                question_id=q_id,
                user_id=user_id
            ).first()

            if user_answer:
                question["user_answer"] = UserAnswerSchema().dump(user_answer)

    return lesson_data


def get_video_id(url):
    """Extracts the YouTube video ID from a URL."""
    pattern = r"(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:watch\?v=|embed\/|shorts\/)|youtu\.be\/)([a-zA-Z0-9_-]{11})"
    match = re.search(pattern, url)
    return match.group(1) if match else None
