import json
from datetime import date, datetime, timezone, time
from backend.models import Task, TaskCompletion, UserMood, UserNote, TaskCompletionEnum, MoodEnum
from backend.extensions import db
from sqlalchemy import func

class TestStudentDashboard:
    """Test cases for the Student Dashboard API endpoint."""
    
    def test_get_dashboard_success(self, client, sample_student, sample_task):
        """Test successful dashboard data retrieval."""
        response = client.get(f'/student/dashboard/{sample_student[3]}/')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Check that all expected keys are present
        expected_keys = ['student_profile', 'student_tasks', 'student_modules', 'weekly_stats', 'mood']
        for key in expected_keys:
            assert key in data
        
        # Check student profile data
        assert data['student_profile']['fname'] == 'John'
        assert data['student_profile']['lname'] == 'Doe'
    
    def test_get_dashboard_with_date(self, client, sample_student, sample_task):
        """Test dashboard retrieval with specific date."""
        test_date = "2024-01-15"
        response = client.get(f'/student/dashboard/{sample_student[3]}/?date={test_date}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'student_tasks' in data
    
    def test_get_dashboard_nonexistent_student(self, client):
        """Test dashboard retrieval for non-existent student."""
        response = client.get('/student/dashboard/99999/')
        
        assert response.status_code == 200  # Should return empty data, not error
        data = json.loads(response.data)
        assert 'student_profile' in data


class TestNewStudentTask:
    """Test cases for creating new student tasks."""
    
    def test_create_task_success(self, client, app, sample_student, sample_category):
        """Test successful task creation."""
        task_data = {
            'name': 'New Test Task',
            'frequency': 'daily',
            'time': '09:00',
            'snooze': "THRICE",
            'notes': 'Test task notes',
            'days_of_week': [1, 1, 1, 1, 1, 0, 0],
            'category_id': sample_category[0],
            'priority': 'medium'
        }
        
        response = client.post(f'/student/dashboard/tasks/{sample_student[3]}/', json=task_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Added a new task successfully'
        
        # Verify task was created in database
        with app.app_context():
            task = Task.query.filter_by(name='New Test Task', user_id=sample_student[3]).first()
            assert task is not None
            assert task.name == 'New Test Task'
    
    def test_create_task_nonexistent_student(self, client, sample_category):
        """Test task creation for non-existent student."""
        task_data = {
            'name': 'New Test Task',
            'frequency': 'daily',
            'time': '09:00',
            'snooze': "THRICE",
            'notes': 'Test task notes',
            'days_of_week': [1, 1, 1, 1, 1, 0, 0],
            'category_id': sample_category[0],
            'priority': 'medium'
        }
        
        response = client.post('/student/dashboard/tasks/99999/', json=task_data)
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == 'The student does not exist'
    
    def test_create_task_nonexistent_category(self, client, sample_student):
        """Test task creation with non-existent category."""
        task_data = {
            'name': 'New Test Task',
            'frequency': 'daily',
            'time': '09:00',
            'snooze': "THRICE",
            'notes': 'Test task notes',
            'days_of_week': [1, 1, 1, 1, 1, 0, 0],
            'category_id': '999',
            'priority': 'medium'
        }
        
        response = client.post(f'/student/dashboard/tasks/{sample_student[3]}/', json=task_data)
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == 'The category does not exist'
    
    def test_create_task_missing_data(self, client, sample_student, sample_category):
        """Test task creation with missing required data."""
        task_data = {
            # missing name field
            'frequency': 'daily',
            'time': '09:00',
            'snooze': "THRICE",
            'notes': 'Test task notes',
            'days_of_week': [1, 1, 1, 1, 1, 0, 0],
            'category_id': sample_category[0],
            'priority': 'medium'
        }
        
        response = client.post(f'/student/dashboard/tasks/{sample_student[3]}/', json=task_data)
        
        assert response.status_code == 500


class TestStudentTasks:
    """Test cases for updating and deleting student tasks."""
    
    def test_update_task_name(self, client, sample_task):
        """Test updating task name."""
        update_data = {
            'name': 'Updated Task Name'
        }
        
        response = client.patch(f'/student/dashboard/tasks/{sample_task[0]}/', json=update_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task updated successfully'
        
        # Verify task was updated in database
        updated_task = Task.query.get(sample_task[0])
        assert updated_task.name == 'Updated Task Name'
    
    def test_complete_task(self, client, sample_task):
        """Test marking a task as completed."""
        completion_data = {
            'completion_status': "complete",
            'notes': 'Task completed successfully'
        }
        
        response = client.patch(f'/student/dashboard/tasks/{sample_task[0]}/', json=completion_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task updated successfully'
        
        # Verify task completion was created
        completion = TaskCompletion.query.filter(
            TaskCompletion.task_id == sample_task[0],
            TaskCompletion.user_id == sample_task[1],
            func.date(TaskCompletion.date) == date.today()
        ).first()
        assert completion is not None
        assert completion.completion_status == TaskCompletionEnum.COMPLETE
    
    def test_complete_task_already_completed(self, client, app, sample_task):
        """Test completing a task that's already completed for today."""
        with app.app_context():
            # First completion
            completion1 = TaskCompletion(
                task_id=sample_task[0],
                user_id=sample_task[1],
                date=date.today(),
                notes='First completion',
                completion_status=TaskCompletionEnum.COMPLETE
            )
            db.session.add(completion1)
            db.session.commit()
        
        # Try to complete again
        completion_data = {
            'completion_status': "complete",
            'notes': 'Second completion attempt'
        }
        
        response = client.patch(f'/student/dashboard/tasks/{sample_task[0]}/', json=completion_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task was already completed'
        
        # Should not create duplicate completion
        with app.app_context():
            completions = TaskCompletion.query.filter(
                TaskCompletion.task_id == sample_task[0],
                TaskCompletion.user_id == sample_task[1],
                func.date(TaskCompletion.date) == date.today()
            ).all()
            assert len(completions) == 1
    
    def test_delete_task_success(self, client, sample_task):
        """Test successful task deletion."""
        response = client.delete(f'/student/dashboard/tasks/{sample_task[0]}/')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task deleted successfully'
        
        # Verify task was deleted
        deleted_task = Task.query.get(sample_task[0])
        assert deleted_task is None
    
    def test_delete_task_nonexistent(self, client):
        """Test deleting non-existent task."""
        response = client.delete('/student/dashboard/tasks/99999/')
        
        assert response.status_code == 404
    
    def test_update_nonexistent_task(self, client):
        """Test updating non-existent task."""
        update_data = {'name': 'Updated Name'}
        response = client.patch('/student/dashboard/tasks/99999/', json=update_data)
        
        assert response.status_code == 404


class TestStudentMoodEndpoint:
    """Test cases for student mood tracking."""
    
    def test_add_mood_success(self, client, sample_student):
        """Test successful mood addition."""
        mood_data = {
            'mood': 'HAPPY'
        }
        
        response = client.post(f'/student/dashboard/{sample_student[3]}/mood/', json=mood_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Mood added successfully'
        assert 'mood' in data

        today_utc = datetime.now(timezone.utc).date()
        start_of_day = datetime.combine(today_utc, time.min).replace(tzinfo=timezone.utc)
        end_of_day = datetime.combine(today_utc, time.max).replace(tzinfo=timezone.utc)

        # Verify mood was added to database
        mood = UserMood.query.filter_by(
            user_id=sample_student[3]
        ).filter(
            UserMood.date >= start_of_day,
            UserMood.date <= end_of_day
        ).first()
        assert mood is not None
        assert mood.mood == MoodEnum.HAPPY
    
    def test_add_mood_invalid_mood(self, client, sample_student):
        """Test adding invalid mood value."""
        mood_data = {
            'mood': 'InvalidMood'
        }
        
        response = client.post(f'/student/dashboard/{sample_student[3]}/mood/', json=mood_data)
        
        assert response.status_code == 500
    
    def test_add_mood_missing_data(self, client, sample_student):
        """Test adding mood with missing data."""
        response = client.post(f'/student/dashboard/{sample_student[3]}/mood/', json={})
        
        assert response.status_code == 500
    
    def test_add_mood_nonexistent_student(self, client):
        """Test adding mood for non-existent student."""
        mood_data = {'mood': 'Happy'}
        response = client.post('/student/dashboard/99999/mood/', json=mood_data)
        
        assert response.status_code == 500


class TestStudentNotes:
    """Test cases for student notes."""
    
    def test_add_note_success(self, client, sample_student):
        """Test successful note addition."""
        note_data = {
            'notes': 'This is a test note'
        }
        
        response = client.post(f'/student/students/{sample_student[3]}/notes', json=note_data)
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Note added'
        assert 'note_id' in data
        
        # Verify note was added to database
        note = UserNote.query.get(data['note_id'])
        assert note is not None
        assert note.notes == 'This is a test note'
        assert note.user_id == sample_student[3]
    
    def test_add_note_missing_data(self, client, sample_student):
        """Test adding note with missing data."""
        response = client.post(f'/student/students/{sample_student[3]}/notes', json={})
        
        assert response.status_code == 500
    
    def test_add_note_nonexistent_student(self, client):
        """Test adding note for non-existent student."""
        note_data = {'notes': 'Test note'}
        response = client.post('/student/students/99999/notes', json=note_data)
        
        assert response.status_code == 404