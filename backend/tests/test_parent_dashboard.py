import json
from datetime import date
from backend.models import TaskCompletion, TaskCompletionEnum
from backend.extensions import db

class TestParentDashboard:
    """Test cases for the Parent Dashboard API endpoint."""
    
    def test_get_dashboard_success(self, client, sample_parent, sample_student, sample_task):
        """Test successful parent dashboard data retrieval."""
        # Link student to parent
        with client.application.app_context():
            from backend.models import User
            student = User.query.get(sample_student[3])
            student.parent_id = sample_parent[2]
            db.session.commit()
        
        response = client.get(f'/parent/dashboard/{sample_parent[2]}/')
        assert response.status_code == 200
        data = json.loads(response.data)
        # Check that response is a list with parent profile and student data
        assert isinstance(data, list)
        assert len(data) >= 1
        # Check parent profile is included
        parent_profile = data[0]
        assert 'parent_profile' in parent_profile
        # Optionally check fields if you know the fixture values
        # assert parent_profile['parent_profile']['fname'] == 'Jane'
        # assert parent_profile['parent_profile']['lname'] == 'Doe'
        # Check student data is included
        if len(data) > 1:
            student_data = data[1]
            # The student's first name is used as the key
            student_fname = sample_student[0].split('.')[0].title()  # Extract first name from email
            assert student_fname in student_data
            student_info = student_data[student_fname]
            expected_keys = ['student_tasks', 'student_modules', 'weekly_stats', 'mood']
            for key in expected_keys:
                assert key in student_info

    def test_get_dashboard_nonexistent_parent(self, client):
        """Test dashboard retrieval for non-existent parent."""
        response = client.get('/parent/dashboard/99999/')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "Parent not found"

class TestTasksApprovement:
    """Test cases for the Tasks Approval API endpoint."""
    
    def test_approve_task_success(self, client, app, sample_task):
        """Test successful task approval."""
        with app.app_context():
            completion = TaskCompletion(
                task_id=sample_task[0],
                user_id=sample_task[1],
                date=date.today(),
                notes='Task completed',
                completion_status=TaskCompletionEnum.COMPLETE
            )
            db.session.add(completion)
            db.session.commit()
            
            # Debug: Check if the completion was created
            created_completion = TaskCompletion.query.filter_by(
                task_id=sample_task[0],
                user_id=sample_task[1]
            ).first()
            assert created_completion is not None, "Task completion was not created"
            
        approval_data = {
            'approved': True,
            'date': date.today().strftime('%Y-%m-%d')
        }
        response = client.patch(f'/parent/dashboard/tasks/{sample_task[0]}/approve/', json=approval_data)
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task approved successfully'
        # Verify task completion status was updated
        with app.app_context():
            updated_completion = TaskCompletion.query.filter_by(
                task_id=sample_task[0],
                user_id=sample_task[1]
            ).first()
            assert updated_completion.completion_status == TaskCompletionEnum.APPROVED

    def test_approve_task_not_approved(self, client, app, sample_task):
        """Test task approval with approved=False."""
        with app.app_context():
            completion = TaskCompletion(
                task_id=sample_task[0],
                user_id=sample_task[1],
                date=date.today(),
                notes='Task completed',
                completion_status=TaskCompletionEnum.COMPLETE
            )
            db.session.add(completion)
            db.session.commit()
            
            # Debug: Check if the completion was created
            created_completion = TaskCompletion.query.filter_by(
                task_id=sample_task[0],
                user_id=sample_task[1]
            ).first()
            assert created_completion is not None, "Task completion was not created"
            
        approval_data = {
            'approved': False,
            'date': date.today().strftime('%Y-%m-%d')
        }
        response = client.patch(f'/parent/dashboard/tasks/{sample_task[0]}/approve/', json=approval_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == 'Task not approved'
        # Verify task completion status was not changed
        with app.app_context():
            updated_completion = TaskCompletion.query.filter_by(
                task_id=sample_task[0],
                user_id=sample_task[1]
            ).first()
            assert updated_completion.completion_status == TaskCompletionEnum.COMPLETE

    def test_approve_task_nonexistent_completion(self, client, sample_task):
        """Test approving task with no completion record for the date."""
        approval_data = {
            'approved': True,
            'date': date.today().strftime('%Y-%m-%d')
        }
        response = client.patch(f'/parent/dashboard/tasks/{sample_task[0]}/approve/', json=approval_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == 'Task completion record not found.'

    def test_approve_task_already_approved(self, client, app, sample_task):
        """Test approving a task that is already approved."""
        with app.app_context():
            completion = TaskCompletion(
                task_id=sample_task[0],
                user_id=sample_task[1],
                date=date.today(),
                notes='Task completed',
                completion_status=TaskCompletionEnum.APPROVED
            )
            db.session.add(completion)
            db.session.commit()
            
            # Debug: Check if the completion was created
            created_completion = TaskCompletion.query.filter_by(
                task_id=sample_task[0],
                user_id=sample_task[1]
            ).first()
            assert created_completion is not None, "Task completion was not created"
            
        approval_data = {
            'approved': True,
            'date': date.today().strftime('%Y-%m-%d')
        }
        response = client.patch(f'/parent/dashboard/tasks/{sample_task[0]}/approve/', json=approval_data)
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == 'Task already approved'

    def test_approve_task_missing_data(self, client, sample_task):
        """Test approving task with missing data (should return 400)."""
        response = client.patch(f'/parent/dashboard/tasks/{sample_task[0]}/approve/', json={})
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['message'] == "Date is required"

    def test_approve_task_nonexistent_task(self, client):
        """Test approving non-existent task."""
        approval_data = {
            'approved': True,
            'date': date.today().strftime('%Y-%m-%d')
        }
        response = client.patch('/parent/dashboard/tasks/99999/approve/', json=approval_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == 'Task completion record not found.' 

class TestLinkStudentAccount:
    """Test cases for the Link Student Account API endpoint."""
    
    def test_link_student_success(self, client, sample_parent, sample_student):
        """Test successful student account linking."""
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == f"Successfully linked {sample_student[0]} with {sample_parent[0]}"
        
        # Verify the student is now linked to the parent
        with client.application.app_context():
            from backend.models import User
            student = User.query.get(sample_student[3])
            assert student.parent_id == sample_parent[2]

    def test_link_student_user_not_found(self, client, sample_parent):
        """Test linking with non-existent user email."""
        link_data = {
            'email': 'nonexistent@example.com',
            'password': 'password123'
        }
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found"

    def test_link_student_invalid_credentials(self, client, sample_parent, sample_student):
        """Test linking with wrong password."""
        link_data = {
            'email': sample_student[0],
            'password': 'wrongpassword'
        }
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "Invalid credentials"

    def test_link_student_already_linked(self, client, sample_parent, sample_student):
        """Test linking a student that's already linked to a parent."""
        # First, link the student
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        
        # Try to link again
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "User already linked to some parent account"

    def test_link_student_parent_not_found(self, client, sample_student):
        """Test linking with non-existent parent ID."""
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.post('/parent/dashboard/99999/link/students', json=link_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "Parent not found"

    def test_link_student_missing_data(self, client, sample_parent):
        """Test linking with missing required data."""
        # Missing email
        link_data = {
            'password': 'password123'
        }
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found"

        # Missing password
        link_data = {
            'email': 'test@example.com'
        }
        response = client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found"

class TestUnlinkStudentAccount:
    """Test cases for the Unlink Student Account API endpoint."""
    
    def test_unlink_student_success(self, client, sample_parent, sample_student):
        """Test successful student account unlinking."""
        # First, link the student
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        
        # Now unlink the student
        unlink_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['message'] == f"Successfully unlinked {sample_student[0]} from {sample_parent[0]}"
        
        # Verify the student is now unlinked
        with client.application.app_context():
            from backend.models import User
            student = User.query.get(sample_student[3])
            assert student.parent_id is None

    def test_unlink_student_user_not_found(self, client, sample_parent):
        """Test unlinking with non-existent user email."""
        unlink_data = {
            'email': 'nonexistent@example.com',
            'password': 'password123'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found"

    def test_unlink_student_invalid_credentials(self, client, sample_parent, sample_student):
        """Test unlinking with wrong password."""
        # First, link the student
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        
        # Try to unlink with wrong password
        unlink_data = {
            'email': sample_student[0],
            'password': 'wrongpassword'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "Invalid credentials"

    def test_unlink_student_not_linked(self, client, sample_parent, sample_student):
        """Test unlinking a student that's not linked to any parent."""
        unlink_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "User is not linked with any parent account"

    def test_unlink_student_wrong_parent(self, client, sample_parent, sample_student):
        """Test unlinking a student from wrong parent account."""
        # First, link the student to the parent
        link_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        client.post(f'/parent/dashboard/{sample_parent[2]}/link/students', json=link_data)
        
        # Try to unlink from a different parent
        unlink_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.delete('/parent/dashboard/99999/unlink/students', json=unlink_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "User is not linked with this parent account"

    def test_unlink_student_parent_not_found(self, client, sample_student):
        """Test unlinking with non-existent parent ID."""
        unlink_data = {
            'email': sample_student[0],
            'password': 'password123'
        }
        response = client.delete('/parent/dashboard/99999/unlink/students', json=unlink_data)
        assert response.status_code == 403
        data = json.loads(response.data)
        assert data['message'] == "User is not linked with any parent account"

    def test_unlink_student_missing_data(self, client, sample_parent):
        """Test unlinking with missing required data."""
        # Missing email
        unlink_data = {
            'password': 'password123'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found"

        # Missing password
        unlink_data = {
            'email': 'test@example.com'
        }
        response = client.delete(f'/parent/dashboard/{sample_parent[2]}/unlink/students', json=unlink_data)
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['message'] == "User not found" 