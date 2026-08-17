from backend.extensions import db
from sqlalchemy import func
from datetime import datetime, timezone, timedelta, date
import enum
from sqlalchemy import Enum

class TaskCompletionEnum(enum.Enum):
    COMPLETE = "complete"
    MISSED = "missed"
    LATE = "late"
    PENDING = "pending"
    APPROVED = "approved"

class AlarmSnoozeEnum(enum.Enum):
    NO_SNOOZE = 0
    ONCE = 1
    TWICE = 2
    THRICE = 3

class AlarmPriority(enum.Enum):
    low = 1
    medium_low = 2
    medium = 3
    medium_high = 4
    high = 5

class MoodEnum(enum.Enum):
    HAPPY = "Happy"
    SAD = "Sad"
    TIRED = "Tired"
    EXCITED = "Excited"
    NEUTRAL = "Neutral"
    STRESSED = "Stressed"

class QuestionTypeEnum(enum.Enum):
    MULTIPLE_CHOICE = "Multiple Choice"
    SHORT_ANSWER = "Short Answer"
    TRUE_FALSE = "True/False"
    FILL_BLANK = "Fill in the Blank"

class UserRoleEnum(enum.Enum):
    PARENT = "parent"
    STUDENT = "student"

class BaseModel(db.Model):
    __abstract__ = True
    extras = db.Column(db.JSON, nullable=True, default={})
    created_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))

class User(BaseModel):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    parent_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    fname = db.Column(db.String(255), nullable=False)
    lname = db.Column(db.String(255), nullable=False)
    gender = db.Column(db.String(5), nullable=False)
    country_code = db.Column(db.String(5), nullable=False)
    mobile = db.Column(db.String(30), nullable=True)
    email = db.Column(db.String(255), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    last_login = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    DOB = db.Column(db.Date, nullable=False)
    role = db.Column(db.Enum(UserRoleEnum), nullable=False)

    parent = db.relationship("User", remote_side=[id], backref="children")
    profile = db.relationship('StudentProfile', backref='user', lazy=True, uselist=False)
    categories = db.relationship('Category', backref='user', lazy=True)

class StudentProfile(BaseModel):
    __tablename__ = 'student_profile'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    grade = db.Column(db.Integer, nullable=False)
    school = db.Column(db.String(255), nullable=False)
    points = db.Column(db.Integer, default=0)

class Category(BaseModel):
    __tablename__ = "category"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    logo = db.Column(db.String(255), nullable=False)
    color = db.Column(db.String(255), nullable=False)

    tasks = db.relationship('Task', backref='category', lazy=True)

class Task(BaseModel):
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    time = db.Column(db.Time, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    snooze = db.Column(Enum(AlarmSnoozeEnum, name="alarm_snooze_enum"), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    days_of_week = db.Column(db.JSON, nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    priority = db.Column(Enum(AlarmPriority, name="alarm_priority_enum"), nullable=False)

    user = db.relationship('User', backref='tasks', lazy=True)
    task_completions = db.relationship("TaskCompletion",
                                       backref='task',
                                       lazy=True,
                                       cascade="all, delete-orphan",
                                       passive_deletes=True,
                                       single_parent=True
                                       )

class TaskCompletion(BaseModel):
    __tablename__ = 'task_completion'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id', ondelete="CASCADE"), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    completion_status = db.Column(db.Enum(TaskCompletionEnum, name="task_completion_enum"), nullable=False)

    user = db.relationship('User', backref='user_task_completions', lazy=True)

class UserMood(BaseModel):
    __tablename__ = "user_mood"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    mood = db.Column(db.Enum(MoodEnum, name="mood_enum"), nullable=False)
    date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    user = db.relationship('User', backref='user_mood', lazy=True)

class UserNote(BaseModel):
    __tablename__ = 'user_notes'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    notes = db.Column(db.Text, nullable=False)
    creation_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = db.relationship('User', backref='user_notes', lazy=True)

class Lesson(BaseModel):
    __tablename__ = 'lessons'
    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey('modules.id', ondelete='CASCADE'), nullable=False)
    video_link = db.Column(db.String(255), nullable=False)
    duration = db.Column(db.Time, nullable=False)
    resources = db.Column(db.JSON, nullable=True)
    module_order = db.Column(db.Integer, nullable=False)

    lesson_questions = db.relationship('LessonQuestion',
                                       backref='lesson',
                                       lazy=True,
                                       cascade="all, delete-orphan",
                                       passive_deletes=True
                                       )

class Module(BaseModel):
    __tablename__ = 'modules'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(255), nullable=False)
    age_group = db.Column(db.Integer, nullable=False)
    objectives = db.Column(db.JSON, nullable=True)
    certification = db.Column(db.Boolean, default=False)
    sample_certificate = db.Column(db.String(255), nullable=True)
    achievements = db.Column(db.JSON,nullable=True)

    lessons = db.relationship('Lesson',
                              backref='module',
                              lazy=True,
                              cascade="all, delete-orphan",
                              passive_deletes=True,
                              single_parent=True
                              )

class Certification(BaseModel):
    __tablename__ = 'certifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    module_id = db.Column(db.Integer, db.ForeignKey('modules.id'))
    date_issued = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    certificate_url = db.Column(db.String(255), nullable=False)

    user = db.relationship('User', backref='user_certifications', lazy=True)
    module = db.relationship('Module', backref='module_certification', lazy=True)

class UserLessonNote(BaseModel):
    __tablename__ = 'user_lesson_notes'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lessons.id'), nullable=False)
    note_text = db.Column(db.Text, nullable=False)

    user = db.relationship('User', backref='user_lesson_notes', lazy=True)
    lesson = db.relationship('Lesson', backref='lesson_notes', lazy=True)

class UserLesson(BaseModel):
    __tablename__ = 'user_lessons'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lessons.id'), nullable=False)
    progression = db.Column(db.Numeric(3, 2), default=0.0, nullable=False)

    user = db.relationship('User', backref='user_lessons', lazy=True)
    lesson = db.relationship('Lesson', backref='user_lesson_progress', lazy=True)

class LessonQuestion(BaseModel):
    __tablename__ = 'lesson_questions'
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lessons.id', ondelete='CASCADE'), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    question_type = db.Column(db.Enum(QuestionTypeEnum, name="question_type_enum"), nullable=False)
    total_marks = db.Column(db.Integer, nullable=False)

    options = db.relationship('QuestionOption',
                              backref='question',
                              lazy=True,
                              cascade="all, delete-orphan",
                              passive_deletes=True,
                              single_parent=True
                              )

class QuestionOption(BaseModel):
    __tablename__ = 'question_options'
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('lesson_questions.id', ondelete="CASCADE"), nullable=False)
    option_text = db.Column(db.String(255), nullable=False)
    is_correct = db.Column(db.Boolean, default=False)

class UserAnswer(BaseModel):
    __tablename__ = 'user_answer'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('lesson_questions.id', ondelete='CASCADE'), nullable=False)
    user_answer = db.Column(db.Text)
    user_option = db.Column(db.Integer, db.ForeignKey('question_options.id', ondelete="CASCADE"))
    is_correct = db.Column(db.Boolean, nullable=False)
    marks_obtained = db.Column(db.Float, nullable=False)

    user = db.relationship('User', backref='user_answers', lazy=True)
    question = db.relationship('LessonQuestion', backref='user_question', lazy=True)
    option = db.relationship('QuestionOption', backref='user_option', lazy=True)

class ModelHelpers:
    @staticmethod
    def get_weekly_task_stats(user_id, target_date=None):
        if target_date is None:
            target_date = date.today()

        days_since_monday = target_date.weekday()
        week_start = target_date - timedelta(days=days_since_monday)
        week_end = week_start + timedelta(days=6)

        task_completions = db.session.query(TaskCompletion).join(Task).filter(
            TaskCompletion.user_id == user_id,
            func.date(TaskCompletion.date) >= week_start,
            func.date(TaskCompletion.date) <= week_end
        ).all()

        active_tasks = db.session.query(Task).filter(
            Task.user_id == user_id,
            Task.is_active == True,
            Task.start_date <= week_end
        ).all()

        weekly_stats = {
            'week_start': week_start,
            'week_end': week_end,
            'total_expected_tasks': 0,
            'total_completed_tasks': 0,
            'completion_rate': 0.0,
            'daily_stats': {}
        }

        current_date = week_start
        for i in range(7):
            day_name = current_date.strftime('%A')
            weekly_stats['daily_stats'][day_name] = {
                'date': current_date,
                'expected_tasks': 0,
                'completed_tasks': 0,
                'completion_rate': 0.0,
                'weekday': current_date.weekday(),
                'tasks': []
            }
            current_date += timedelta(days=1)

        for task in active_tasks:
            current_date = week_start
            for i in range(7):
                day_name = current_date.strftime('%A')
                current_weekday = current_date.weekday()
                should_run_today = False

                if task.snooze == AlarmSnoozeEnum.NO_SNOOZE:
                    if task.start_date == current_date:
                        should_run_today = True
                else:
                    task_days = task.days_of_week
                    if isinstance(task_days, str):
                        import json
                        task_days = json.loads(task_days)

                    if isinstance(task_days, list) and len(task_days) == 7:
                        if task_days[current_weekday] == 1:
                            should_run_today = True

                if should_run_today and current_date >= task.start_date:
                    weekly_stats['daily_stats'][day_name]['expected_tasks'] += 1
                    weekly_stats['daily_stats'][day_name]['tasks'].append({
                        'task_id': task.id,
                        'task_name': task.name,
                        'category': {
                            'id': task.category.id,
                            'name': task.category.name
                        },
                        'priority': task.priority.name if hasattr(task.priority, 'name') else str(task.priority),
                        'completed': False
                    })
                    weekly_stats['total_expected_tasks'] += 1

                current_date += timedelta(days=1)

        for completion in task_completions:
            completion_date = completion.date.date() if hasattr(completion.date, 'date') else completion.date
            day_name = completion_date.strftime('%A')

            if day_name in weekly_stats['daily_stats']:
                for task_info in weekly_stats['daily_stats'][day_name]['tasks']:
                    if task_info['task_id'] == completion.task_id:
                        task_info['completed'] = True
                        task_info['completion_status'] = completion.completion_status.value
                        break

                if completion.completion_status.value in ['complete', 'approved']:
                    weekly_stats['daily_stats'][day_name]['completed_tasks'] += 1
                    weekly_stats['total_completed_tasks'] += 1

        if weekly_stats['total_expected_tasks'] > 0:
            weekly_stats['completion_rate'] = round(
                (weekly_stats['total_completed_tasks'] / weekly_stats['total_expected_tasks']) * 100, 2
            )

        for day_stats in weekly_stats['daily_stats'].values():
            if day_stats['expected_tasks'] > 0:
                day_stats['completion_rate'] = round(
                    (day_stats['completed_tasks'] / day_stats['expected_tasks']) * 100, 2
                )

        weekly_stats['week_start'] = weekly_stats['week_start'].isoformat()
        weekly_stats['week_end'] = weekly_stats['week_end'].isoformat()

        for day_stats in weekly_stats['daily_stats'].values():
            if isinstance(day_stats['date'], date):
                day_stats['date'] = day_stats['date'].isoformat()
        return weekly_stats

def create_default_categories_for_user(user_session):
    default_categories_data = [
        {'name': 'Study', 'logo': 'ri-book-open-line', 'color': '#3B82F6'},
        {'name': 'Health', 'logo': 'ri-heart-line', 'color': '#22C55E'},
        {'name': 'Chores', 'logo': 'ri-home-line', 'color': '#F59E0B'},
        {'name': 'Fun', 'logo': 'ri-gamepad-line', 'color': '#8B5CF6'}
    ]
    for cat_data in default_categories_data:
        new_category = Category(
            user_id=user_session.id,
            name=cat_data['name'],
            logo=cat_data['logo'],
            color=cat_data['color']
        )
        db.session.add(new_category)
