from flask import request, current_app
from datetime import datetime, date, time, timezone
from flask_restful import Resource
from sqlalchemy import func
from backend.utils import get_user_tasks, get_user_modules, get_mood_today
from backend.models import (
    ModelHelpers, Task, TaskCompletion, Category, UserMood, UserNote,
    User, AlarmPriority, AlarmSnoozeEnum, TaskCompletionEnum, MoodEnum
)
from backend.schemas import *
from backend.extensions import db

class StudentDashboard(Resource):
    def get(self, student_id):
        date_obj = request.args.get("date")
        
        student_obj = db.session.query(User).filter(User.id == student_id).first()
        if not student_obj:
            return {"message": "Student not found"}, 404
            
        student_profile = UserSchema().dump(student_obj)
        
        #--------------------- Get Student Tasks ------------------------#
        student_tasks = get_user_tasks(student_id, date_obj)

        #--------------------- Get Learning Modules ---------------------#
        student_modules = get_user_modules(student_id)

        #--------------------- Get Student Statistics -------------------#
        weekly_stats = ModelHelpers.get_weekly_task_stats(student_id, target_date=date.today())

        return {
            'student_profile': student_profile,
            'student_tasks': student_tasks,
            'student_modules': student_modules,
            'weekly_stats': weekly_stats,
            'mood': get_mood_today(student_id)
        }, 200

class NewStudentTask(Resource):
    def post(self,student_id):
        data = request.get_json()
        student=User.query.get(student_id)
        if not student:
            return {"message":"The student does not exist"}, 404

        existing_task = Task.query.filter_by(
            user_id=student.id,
            time=datetime.strptime(data['time'], '%H:%M').time(),
            days_of_week=data['days_of_week']
        ).first()

        if existing_task:
            return {"message":"A task for the exact sequence of days already exists."}, 400

        try:
            category_obj = Category.query.get(data['category_id'])
            if not category_obj:
                return {"message":"Invalid Category"}, 400
            
            # Handle case conversion for priority (convert to lowercase)
            priority_value = data['priority'].lower()
            
            # Validate enum values before using them
            if priority_value not in AlarmPriority.__members__:
                return {"message": f"Invalid priority value. Must be one of: {list(AlarmPriority.__members__.keys())}"}, 400

            current_app.logger.debug(data['days_of_week'])
            extras_data = {}
            if 'duration' in data:
                extras_data['duration'] = data['duration']
            
            days_of_week = data['days_of_week']
            days_of_week_list = [idx for idx,value in enumerate(days_of_week) if value=='1']
            current_app.logger.info(days_of_week_list)
            new_task = Task(
                user_id=student.id,
                name=data['name'],
                time=datetime.strptime(data['time'], '%H:%M').time(),
                start_date=date.today(),
                snooze=AlarmSnoozeEnum[data["snooze"].upper()],
                notes=data['notes'],
                days_of_week=days_of_week_list,
                category_id=category_obj.id,
                priority=AlarmPriority[priority_value],
                extras=extras_data,
            )
            db.session.add(new_task)
            db.session.commit()
            return {
                "message":"Added a new task successfully"
            }, 200
        except KeyError as e:
            return {"message": f"Invalid enum value: {str(e)}"}, 400
        except Exception as e:
            db.session.rollback()
            return {"message": f"Error creating task: {str(e)}"}, 500

class StudentTasks(Resource):
    def patch(self,task_id):
        data = request.get_json()
        task = Task.query.get_or_404(task_id)
        student_id = task.user_id

        if 'name' in data:
            task.name=data["name"]

        if "completion_status" in data:
            student_profile = StudentProfile.query.filter_by(user_id=student_id).first()
            today = datetime.now(timezone.utc)
            status = data["completion_status"].upper()
            existing = TaskCompletion.query.filter(
                            TaskCompletion.task_id == task_id,
                            TaskCompletion.user_id == student_id,
                            func.date(TaskCompletion.date) == date.today()
                ).first()
            if status :
                if status == "COMPLETE":
                    points = 3
                elif status == "LATE":
                    points = 1
                elif status == "MISSED":
                    points = -1
                else:
                    points = 0
                if existing:
                    if existing.completion_status == TaskCompletionEnum["COMPLETE"]:
                        return {"message": "Task was already completed"}, 200
                    existing.completion_status = TaskCompletionEnum[status]
                    existing.notes = data.get("notes", "")
                else:
                    completion = TaskCompletion(
                        task_id=task_id,
                        user_id=student_id,
                        date=today,
                        notes=data["notes"],
                        completion_status=status,
                    )
                    db.session.add(completion)

                student_profile.points = student_profile.points + points
        db.session.commit()
        return {"message":"Task updated successfully"},200

    def delete(self,task_id):
        task = Task.query.get_or_404(task_id)
        try:
            task_completions = TaskCompletion.query.filter_by(task_id=task_id).all()
            for completion in task_completions:
                db.session.delete(completion)
            db.session.delete(task)
            db.session.commit()
            return {"message":"Task deleted successfully"},200
        except Exception as e:
            db.session.rollback()
            return {"message":f'Error deleting task - {str(e)}'},500

class StudentMoodEndpoint(Resource):
    def post(self,student_id):
        data = request.get_json()
        today_utc = datetime.now(timezone.utc).date()
        start_of_day = datetime.combine(today_utc, time.min).replace(tzinfo=timezone.utc)
        end_of_day = datetime.combine(today_utc, time.max).replace(tzinfo=timezone.utc)

        existing_mood = UserMood.query.filter(
            UserMood.user_id == student_id,
            UserMood.date >= start_of_day,
            UserMood.date <= end_of_day
        ).first()

        try:
            # Map the mood values correctly
            mood_mapping = {
                'Excellent': 'HAPPY',
                'Good': 'NEUTRAL', 
                'Okay': 'NEUTRAL',
                'Stressed': 'STRESSED',
                'Tired': 'TIRED'
            }
            
            mood_value = mood_mapping.get(data["mood"], data["mood"].upper())
            
            if existing_mood:
                existing_mood.mood = MoodEnum[mood_value]
                message = "Mood updated successfully"
            else:
                student_mood = UserMood(
                    user_id=student_id,
                    mood=MoodEnum[mood_value]
                )
                message = "Mood logged successfully"
                db.session.add(student_mood)
            db.session.commit()
            return {
                "message": message,
                "mood": data["mood"]
            }, 200
        except KeyError as e:
            db.session.rollback()
            return {"message": f"Invalid mood value: {data.get('mood', 'None')}"}, 400
        except Exception as e:
            db.session.rollback()
            return {"message": "Something went wrong :("}, 500

class StudentNotes(Resource):
    def post(self, student_id):
        data = request.get_json()
        student = User.query.get_or_404(student_id)
        try:
            note = UserNote(user_id=student.id, notes=data["notes"])
            db.session.add(note)
            db.session.commit()
            return {"message": "Note added", "note_id": note.id}, 200
        except Exception as e:
            db.session.rollback()
            return {"message": "There was an error in adding notes"}, 500

class CategoryResource(Resource):
    def get(self, student_id):
        student = User.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404

        categories = Category.query.filter_by(user_id=student_id).all()
        
        if categories:
            categories_data = [
                {
                    'id': category.id,
                    'name': category.name,
                    'logo': category.logo,
                    'color': category.color,
                    'created_at': category.created_at.isoformat()
                } for category in categories
            ]
            return categories_data, 200
        
        return [], 200

    def post(self, student_id):
        data = request.get_json()
        
        required_fields = ['name', 'logo', 'color']
        for field in required_fields:
            if field not in data or not data[field]:
                return {"message": f"'{field}' is required"}, 400
        
        student = User.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
            
        existing_category = Category.query.filter_by(name=data['name'], user_id=student_id).first()
        if existing_category:
            return {"message": "A category with this name already exists for this user"}, 400
        
        try:
            new_category = Category(
                name=data['name'].strip(),
                logo=data['logo'],
                color=data['color'],
                user_id=student_id  # Associate the category with the student
            )
            
            db.session.add(new_category)
            db.session.commit()
            db.session.refresh(new_category)
            
            # Return the created category data
            category_data = {
                'id': new_category.id,
                'name': new_category.name,
                'logo': new_category.logo,
                'color': new_category.color,
                'created_at': new_category.created_at.isoformat()
            }
            
            return {
                "message": "Category created successfully",
                "category": category_data
            }, 201 # Use 201 Created for successful resource creation
            
        except Exception as e:
            db.session.rollback()
            # Log the exception for debugging purposes
            print(f"Error creating category: {e}") 
            return {"message": f"An internal error occurred while creating the category."}, 500

