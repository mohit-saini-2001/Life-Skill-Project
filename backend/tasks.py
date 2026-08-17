from celery import Celery,shared_task
from flask import current_app
from backend import db
from celery.schedules import crontab
from backend.models import (
 Task, TaskCompletion, TaskCompletionEnum
)
from backend.utils import get_utc_today
from sqlalchemy import func, and_, text
from backend.config import Config


celery=Celery(__name__,
                  timezone='UTC',
                  broker=Config.CELERY_BROKER_URL,
                  backend=Config.CELERY_RESULT_BACKEND,
                  imports=('backend.tasks',)
                  )

celery.autodiscover_tasks(['backend'])

@shared_task
def populate_task_completions():
    '''runs every day and populates task completion for all active tasks of every users.'''
    current_app.logger.info("populate_task_completions doing now")
    from backend.app import app
    with app.app_context():
        utc_today = get_utc_today()
        day_index = utc_today.weekday()
        tasks = (
            db.session.query(Task).filter(
                and_(
                    Task.is_active == True,
                    text(f"{day_index} IN (SELECT value FROM json_each({Task.days_of_week.expression}))")
                )
            )
        )
        current_app.logger.info(tasks)
        try:
            for task in tasks:
                exists = TaskCompletion.query.filter(
                    TaskCompletion.task_id==task.id,
                    TaskCompletion.user_id==task.user_id,
                    func.date(TaskCompletion.date) == utc_today
                ).first()
                if exists:
                    continue

                task_completion = TaskCompletion(
                        user_id = task.user_id,
                        task_id = task.id,
                        notes = '',
                    completion_status = TaskCompletionEnum.PENDING
                )
                db.session.add(task_completion)
                current_app.logger.info(task_completion.date)
            db.session.commit()
            return {"message":"Task Completions updated for today"}
        except Exception as e:
            db.session.rollback()
            return {"message":f"Could not update task completions {str(e)}"}

celery.conf.beat_schedule = {
    'populate_task_completions':{
        'task':'backend.tasks.populate_task_completions',
        'schedule':crontab(hour=15, minute=0),
    }
}