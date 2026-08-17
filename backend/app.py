from backend import create_app
from backend.extensions import db
from backend.config import Config
import os
from backend.models import Module, Lesson, LessonQuestion, QuestionOption, QuestionTypeEnum
import datetime

app = create_app()
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

@app.cli.command('seed-db')
def seed_database():
    with app.app_context():
        try:
            from backend.seed_data import initial_modules_data
            app.logger.info("Populating database with initial values")
            for module in initial_modules_data:
                app.logger.info("In the first for loop")
                if Module.query.filter_by(name=initial_modules_data[module]['title']).first():
                    app.logger.info(f"{module} already exists, skipping")
                    continue
                module_obj = Module(
                    name = initial_modules_data[module]['title'],
                    category = module,
                    age_group = 9,
                    objectives = initial_modules_data[module]['learningObjectives'],
                    certification = False,
                    achievements = initial_modules_data[module]['achievements']
                )
                db.session.add(module_obj)
                db.session.flush()
                for lesson in initial_modules_data[module]['lessons']:
                    hours = lesson['duration']//60
                    minutes = lesson['duration']%60
                    duration_time = datetime.time(hour=hours, minute=minutes)
                    lesson_obj = Lesson(
                        module_id = module_obj.id,
                        video_link = lesson['videoUrl'],
                        duration = duration_time,
                        module_order = lesson['id'],
                        extras = {
                            'title':lesson['title'],
                            'description':lesson['description'],
                            'views':lesson['views'],
                            'channel':lesson['channel'],
                        }
                    )
                    db.session.add(lesson_obj)
                    db.session.flush()
                    lesson_questions = lesson.get('lesson_questions', {})
                    if lesson_questions:
                        for question,options in lesson['lesson_questions'].items():
                            lesson_question_obj = LessonQuestion(
                                lesson_id=lesson_obj.id,
                                question_text = question,
                                question_type = QuestionTypeEnum['MULTIPLE_CHOICE'],
                                total_marks = 1
                            )
                            db.session.add(lesson_question_obj)
                            db.session.flush()
                            for option in options:
                                question_option_obj = QuestionOption(
                                    question_id= lesson_question_obj.id,
                                    option_text = option[0],
                                    is_correct = option[1]
                                )
                                db.session.add(question_option_obj)
            db.session.commit()
        except Exception as e:
            app.logger.error(f"Failed to add the initial modules data to the database {str(e)}")
            raise e

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    