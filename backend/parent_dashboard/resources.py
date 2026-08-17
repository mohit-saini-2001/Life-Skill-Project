from flask import  request, jsonify
from datetime import datetime, date, timedelta
from flask_restful import Resource
from backend.utils import get_user_tasks, get_user_modules,get_mood_today
from backend.models import ModelHelpers, TaskCompletion,User,TaskCompletionEnum, UserRoleEnum, StudentProfile
from backend.extensions import db
import logging
from backend.schemas import UserSchema
from werkzeug.security import check_password_hash

class ParentDashboard(Resource):
    def get(self,parent_id):
        date_obj = request.args.get("date")
        parent_obj = User.query.get(parent_id)
        if parent_obj is None:
            return {"message": "Parent not found"}, 404
        if parent_obj.role==UserRoleEnum["STUDENT"]:
            return {"message": f"There was some issue, your role is Student"}, 404

        parent_students = User.query.filter_by(parent_id=parent_obj.id).all()
        parent_profile = UserSchema().dump(parent_obj)

        parent_dashboard_components=[{"parent_profile":parent_profile}]
        notifications = []


        for student in parent_students:
            raw_student_tasks = get_user_tasks(student.id, date_obj)
            student_tasks = []
            for t in raw_student_tasks:

                if hasattr(t, "priority") and t.priority:
                    priority_label = t.priority.name.capitalize()
                else:
                    priority_label = "Default"
                student_tasks.append({
                    "id": t["id"],
                    "task_name": t["name"],
                    "priority": priority_label,
                    "due_date": getattr(t, "due_date", None) or getattr(t, "start_date", None) or "No due date",
                    "approved": getattr(t, "approved", False),
                })

            student_modules = get_user_modules(student.id)
            weekly_stats = ModelHelpers.get_weekly_task_stats(student.id, target_date=date.today())
            last_weekly_stats = ModelHelpers.get_weekly_task_stats(student.id, target_date=date.today() - timedelta(days=7))
            student_profile = StudentProfile.query.filter_by(user_id=student.id).first()
            parent_dashboard_components.append({
                student.fname: {
                    "student_email": student.email,
                    "student_tasks": student_tasks,
                    "student_modules": student_modules,
                    "weekly_stats": weekly_stats,
                    "last_weekly_stats": last_weekly_stats,
                    "mood": get_mood_today(student.id),
                    "points": student_profile.points if student_profile else 0
                }
            })

            try:
                recent = (TaskCompletion.query
                          .filter(TaskCompletion.user_id == student.id)
                          .order_by(TaskCompletion.date.desc())
                          .limit(10)
                          .all())
                for c in recent:
                    if c.completion_status == TaskCompletionEnum.MISSED:
                        notifications.append({
                            "student_id": student.id,
                            "student_name": student.fname,
                            "type": "missed_task",
                            "message": f"{student.fname} missed a task on {c.date.date().isoformat()}",
                            "date": c.date.isoformat()
                        })
                    elif c.completion_status == TaskCompletionEnum.PENDING:
                        notifications.append({
                            "student_id": student.id,
                            "student_name": student.fname,
                            "type": "approval_pending",
                            "message": f"Approval pending for {student.fname}'s task",
                            "date": c.date.isoformat()
                        })
            except Exception:
                logging.exception(f"Failed to collect notifications for student {student.id}")



        return jsonify(parent_dashboard_components)

class TasksApprovement(Resource):
    def patch(self,task_id):
        data = request.get_json()
        date_obj = data.get("date")

        if date_obj is None:
            return {"message": "Date is required"}, 400

        if isinstance(date_obj, str):
            target_date = datetime.strptime(date_obj, "%Y-%m-%d").date()
        else:
            target_date = datetime.strptime(date_obj, "%Y-%m-%d").date()
        try:

            from sqlalchemy import func
            task_completion = (
                TaskCompletion.query
                .filter(TaskCompletion.task_id == task_id,
                        func.date(TaskCompletion.date) == target_date)
                .first()
            )
        except Exception as e:
            return {"message": f"There was an error retrieving task completion: {str(e)}"}, 500

        if not task_completion:
            return {"message": "Task completion record not found."}, 404
        if data.get("approved") is True:
            if task_completion.completion_status != TaskCompletionEnum.APPROVED:
                task_completion.completion_status = TaskCompletionEnum.APPROVED
                db.session.commit()
                return {"message": "Task approved successfully"}, 200
            else:
                return {"message": "Task already approved"}, 200
        else:
            return {"message":"Task not approved"}, 403

class LinkStudentAccount(Resource):
    def post(self,parent_id):
        data = request.get_json()

        user_email=data.get("email")
        user_password=data.get("password")
        user_obj=User.query.filter_by(email=user_email).first()
        if user_obj.role==UserRoleEnum.PARENT:
            return {"message":"Cannot link a parent account with another parent account"},422

        if not user_obj:
            return {"message": "User not found"}, 404

        if not check_password_hash(user_obj.password, user_password):
            return {"message": "Invalid credentials"}, 403

        if user_obj.parent_id is not None:
            return {"message": "User already linked to some parent account"}, 403
        elif user_obj.parent_id == parent_id:
            return {"message": "User is already linked in your account"}

        parent_obj = User.query.get(parent_id)
        if parent_obj is None:
            return {"message": "Parent not found"}, 404
        try:
            user_obj.parent_id = parent_obj.id
            db.session.commit()
            return {"message": f"Successfully linked {user_obj.email} with {parent_obj.email}"}, 200
        except Exception as e:
            return {"message": f"There was an error linking parent account: {str(e)}"}, 500

class UnlinkStudentAccount(Resource):
    def delete(self,parent_id):
        data = request.get_json()

        user_email=data.get("email")
        user_password=data.get("password")

        user_obj=User.query.filter_by(email=user_email).first()
        if user_obj is None:
            return {"message": "User not found"}, 404

        if not check_password_hash(user_obj.password, user_password):
            return {"message": "Invalid credentials"}, 403

        if user_obj.parent_id is None:
            return {"message": "User is not linked with any parent account"}, 403
        elif user_obj.parent_id != parent_id:
            return {"message": "User is not linked with this parent account"}, 403

        parent_obj = User.query.get(parent_id)

        if  parent_obj is None:
            return {"message": "Parent not found"}, 404

        try:
            user_obj.parent_id = None
            db.session.commit()
            return {"message": f"Successfully unlinked {user_obj.email} from {parent_obj.email}"}, 200
        except Exception as e:
            return {"message": f"There was an error unlinking parent account"}, 500
