from flask_admin.contrib.sqla import ModelView
from backend.models import (
User, StudentProfile, UserNote, UserAnswer, UserMood, UserLesson, UserLessonNote, Category, Certification,
Task, TaskCompletion, Module, Lesson, LessonQuestion, QuestionOption
)
from backend.extensions import admin, db


def enum_to_choices(enum_cls):
    return [(e.name, e.value) for e in enum_cls]


ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "secret123"

class FullAccessModelView(ModelView):
    can_create = True
    can_edit = True
    can_delete = True

admin.add_view(FullAccessModelView(User, db.session))
admin.add_view(FullAccessModelView(StudentProfile, db.session))
admin.add_view(FullAccessModelView(UserNote, db.session))
admin.add_view(FullAccessModelView(UserAnswer, db.session))
admin.add_view(FullAccessModelView(UserMood, db.session))
admin.add_view(FullAccessModelView(UserLesson, db.session))
admin.add_view(FullAccessModelView(UserLessonNote, db.session))
admin.add_view(FullAccessModelView(Category, db.session))
admin.add_view(FullAccessModelView(Task, db.session))

# FULL ACCESS
admin.add_view(FullAccessModelView(Certification, db.session))
admin.add_view(FullAccessModelView(TaskCompletion, db.session))
admin.add_view(FullAccessModelView(Module, db.session))
admin.add_view(FullAccessModelView(Lesson, db.session))
admin.add_view(FullAccessModelView(LessonQuestion, db.session))
admin.add_view(FullAccessModelView(QuestionOption, db.session))

