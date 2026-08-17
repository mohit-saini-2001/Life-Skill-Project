from marshmallow import fields, Schema
from backend.models import (
User, StudentProfile, Category, Task, TaskCompletion, UserMood, UserNote, Lesson, Module, Certification, UserLessonNote,
UserLesson, LessonQuestion, QuestionOption, UserAnswer,TaskCompletionEnum, AlarmSnoozeEnum, AlarmPriority,
MoodEnum, QuestionTypeEnum, UserRoleEnum
)
from backend.extensions import ma

# Enums
class TaskCompletionEnumField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None

    def _deserialize(self, value, attr, data, **kwargs):
        return TaskCompletionEnum(value)

class AlarmSnoozeEnumField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None
    def _deserialize(self, value, attr, data, **kwargs):
        return AlarmSnoozeEnum(value)

class AlarmPriorityField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None
    def _deserialize(self, value, attr, data, **kwargs):
        return AlarmPriority(value)

class MoodEnumField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None
    def _deserialize(self, value, attr, data, **kwargs):
        return MoodEnum(value)

class QuestionTypeEnumField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None
    def _deserialize(self, value, attr, data, **kwargs):
        return QuestionTypeEnum(value)

class RoleEnumField(fields.Field):
    def _serialize(self, value, attr, obj, **kwargs):
        return value.value if value else None
    def _deserialize(self, value, attr, data, **kwargs):
        return UserRoleEnum(value)

# models
class TaskCompletionSchema(ma.SQLAlchemyAutoSchema):
    completion_status = TaskCompletionEnumField()

    class Meta:
        model = TaskCompletion
        include_fk = True
        load_instance = True

class TaskSchema(ma.SQLAlchemyAutoSchema):
    category = fields.Nested('CategorySchema')

    class Meta:
        model = Task
        include_fk = True
        include_relationships = True
        load_instance = True
        exclude=('user',"task_completions")

class UserSchema(ma.SQLAlchemyAutoSchema):
    user_notes = fields.Nested('UserNoteSchema', many=True)
    user_task_completions = fields.Nested('TaskCompletionSchema', many=True)
    user_certifications = fields.Nested('CertificationSchema', many=True)
    tasks = fields.Nested('TaskSchema', many=True)
    parent = fields.Nested(lambda: UserSchema(only=("id","fname","lname","email","mobile","user_mood")), allow_none=True)
    profile = fields.Nested("StudentProfileSchema")
    category = fields.Nested('CategorySchema', many=True)

    class Meta:
        model = User
        include_relationships = True
        load_instance = True
        exclude = ('password','user_mood')

class StudentProfileSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = StudentProfile
        include_relationships = False
        load_instance = True

class UserLessonNoteSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = UserLessonNote
        include_fk = True
        load_instance = True

class UserLessonSchema(ma.SQLAlchemyAutoSchema):
    progression = fields.Float()
    class Meta:
        model = UserLesson
        include_fk = True
        load_instance = True

class LessonQuestionSchema(ma.SQLAlchemyAutoSchema):
    options = fields.Nested('QuestionOptionSchema', many=True)
    user_answer = fields.Nested('UserAnswerSchema')

    class Meta:
        model = LessonQuestion
        include_fk = True
        load_instance = True

class QuestionOptionSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = QuestionOption
        include_fk = True
        load_instance = True

class UserAnswerSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = UserAnswer
        include_fk = True
        load_instance = True

class UserNoteSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = UserNote
        include_fk = True
        load_instance = True

class LessonSchema(ma.SQLAlchemyAutoSchema):
    lesson_questions = fields.Nested(LessonQuestionSchema, many=True)
    module = fields.Nested('ModuleSchema')
    lesson_notes = fields.Nested('UserLessonNoteSchema', many=True)
    user_lesson_progress = fields.Nested('UserLessonSchema', many=True)
    class Meta:
        model = Lesson
        include_fk = True
        include_relationships = True
        load_instance = True

class ModuleSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Module
        include_relationships = True
        load_instance = True

class CertificationSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Certification
        include_fk = True
        load_instance = True

class CategorySchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Category
        include_fk = True
        include_relationships = True
        load_instance = True
        exclude=("tasks",)

class UserMoodSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = UserMood
        include_fk = True
        include_relationships = True
        load_instance = True

# Custom schemas
class ModuleProgressSchema(Schema):
    id = fields.Integer()
    module_name = fields.String()
    category = fields.String()
    average_progression = fields.Float()