import json


class TestStudentModule:
    """Test cases for the Student Module API endpoint."""
    
    def test_get_module_info_success(self, client, sample_student, sample_module):
        """Test successful module information retrieval."""
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id={sample_module.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Check that module_info is present
        assert 'module_info' in data
        module_info = data['module_info']
        
        # Verify module information
        assert module_info['name'] == 'Test Module'
        assert module_info['category'] == 'Life Skills'
        assert module_info['age_group'] == 10
        assert module_info['certification'] == False
    
    def test_get_module_info_nonexistent_module(self, client, sample_student):
        """Test module information retrieval for non-existent module."""
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id=99999')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'module_info' in data
        # Should return None or empty data for non-existent module
        assert data['module_info'] is None or data['module_info'] == {}
    
    def test_get_module_info_nonexistent_student(self, client, sample_module):
        """Test module information retrieval for non-existent student."""
        response = client.get(f'/learning-modules/student/99999?module_id={sample_module[0]}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'module_info' in data
    
    def test_get_module_info_missing_module_id(self, client, sample_student):
        """Test module information retrieval without module_id parameter."""
        response = client.get(f'/learning-modules/student/{sample_student.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'module_info' in data
        # Should handle missing module_id gracefully
    
    def test_get_module_info_with_lessons(self, client, app, sample_student, sample_module):
        """Test module information retrieval with lessons."""
        from models import Lesson
        
        with app.app_context():
            # Create lessons for the module
            lesson1 = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video1',
                duration='00:15:00',
                resources={'pdf': 'https://example.com/resource1.pdf'},
                module_order=1
            )
            
            lesson2 = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video2',
                duration='00:20:00',
                resources={'pdf': 'https://example.com/resource2.pdf'},
                module_order=2
            )
            
            db.session.add(lesson1)
            db.session.add(lesson2)
            db.session.commit()
        
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id={sample_module.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        module_info = data['module_info']
        
        # Check that lessons are included
        assert 'lessons' in module_info
        lessons = module_info['lessons']
        assert len(lessons) == 2
        
        # Check lesson details
        assert lessons[0]['video_link'] == 'https://example.com/video1'
        assert lessons[0]['duration'] == '00:15:00'
        assert lessons[1]['video_link'] == 'https://example.com/video2'
        assert lessons[1]['duration'] == '00:20:00'
    
    def test_get_module_info_with_student_progress(self, client, app, sample_student, sample_module):
        """Test module information retrieval with student progress."""
        from models import Lesson, StudentLesson
        
        with app.app_context():
            # Create a lesson
            lesson = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video1',
                duration='00:15:00',
                resources={'pdf': 'https://example.com/resource1.pdf'},
                module_order=1
            )
            db.session.add(lesson)
            db.session.commit()
            
            # Create student progress
            student_lesson = StudentLesson(
                student_id=sample_student.id,
                lesson_id=lesson.id,
                progression=0.75  # 75% completed
            )
            db.session.add(student_lesson)
            db.session.commit()
        
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id={sample_module.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        module_info = data['module_info']
        
        # Check that student progress is included
        assert 'lessons' in module_info
        lessons = module_info['lessons']
        assert len(lessons) == 1
        
        # Check that student lesson progress is included
        lesson = lessons[0]
        assert 'student_lesson_progress' in lesson
        progress = lesson['student_lesson_progress']
        assert len(progress) == 1
        assert progress[0]['progression'] == 0.75
    
    def test_get_module_info_with_student_notes(self, client, app, sample_student, sample_module):
        """Test module information retrieval with student notes."""
        from models import Lesson, StudentLessonNote
        
        with app.app_context():
            # Create a lesson
            lesson = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video1',
                duration='00:15:00',
                resources={'pdf': 'https://example.com/resource1.pdf'},
                module_order=1
            )
            db.session.add(lesson)
            db.session.commit()
            
            # Create student note
            note = StudentLessonNote(
                student_id=sample_student.id,
                lesson_id=lesson.id,
                note_text='This is a test note about the lesson'
            )
            db.session.add(note)
            db.session.commit()
        
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id={sample_module.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        module_info = data['module_info']
        
        # Check that student notes are included
        assert 'lessons' in module_info
        lessons = module_info['lessons']
        assert len(lessons) == 1
        
        lesson = lessons[0]
        assert 'lesson_notes' in lesson
        notes = lesson['lesson_notes']
        assert len(notes) == 1
        assert notes[0]['note_text'] == 'This is a test note about the lesson'
    
    def test_get_module_info_complete_scenario(self, client, app, sample_student, sample_module):
        """Test module information retrieval with complete scenario (lessons, progress, notes)."""
        from models import Lesson, StudentLesson, StudentLessonNote
        
        with app.app_context():
            # Create multiple lessons
            lesson1 = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video1',
                duration='00:15:00',
                resources={'pdf': 'https://example.com/resource1.pdf'},
                module_order=1
            )
            
            lesson2 = Lesson(
                module_id=sample_module.id,
                video_link='https://example.com/video2',
                duration='00:20:00',
                resources={'pdf': 'https://example.com/resource2.pdf'},
                module_order=2
            )
            
            db.session.add(lesson1)
            db.session.add(lesson2)
            db.session.commit()
            
            # Create student progress for first lesson
            student_lesson1 = StudentLesson(
                student_id=sample_student.id,
                lesson_id=lesson1.id,
                progression=0.5  # 50% completed
            )
            
            # Create student note for second lesson
            note = StudentLessonNote(
                student_id=sample_student.id,
                lesson_id=lesson2.id,
                note_text='Important note about lesson 2'
            )
            
            db.session.add(student_lesson1)
            db.session.add(note)
            db.session.commit()
        
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id={sample_module.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        module_info = data['module_info']
        
        # Check module details
        assert module_info['name'] == 'Test Module'
        assert module_info['category'] == 'Life Skills'
        
        # Check lessons
        assert 'lessons' in module_info
        lessons = module_info['lessons']
        assert len(lessons) == 2
        
        # Check first lesson has progress
        lesson1_data = lessons[0]
        assert lesson1_data['video_link'] == 'https://example.com/video1'
        assert 'student_lesson_progress' in lesson1_data
        progress = lesson1_data['student_lesson_progress']
        assert len(progress) == 1
        assert progress[0]['progression'] == 0.5
        
        # Check second lesson has note
        lesson2_data = lessons[1]
        assert lesson2_data['video_link'] == 'https://example.com/video2'
        assert 'lesson_notes' in lesson2_data
        notes = lesson2_data['lesson_notes']
        assert len(notes) == 1
        assert notes[0]['note_text'] == 'Important note about lesson 2'
    
    def test_get_module_info_invalid_student_id(self, client, sample_module):
        """Test module information retrieval with invalid student ID format."""
        response = client.get(f'/learning-modules/student/invalid_id?module_id={sample_module.id}')
        
        assert response.status_code == 404  # Should return 404 for invalid ID format
    
    def test_get_module_info_invalid_module_id(self, client, sample_student):
        """Test module information retrieval with invalid module ID format."""
        response = client.get(f'/learning-modules/student/{sample_student.id}?module_id=invalid_id')
        
        assert response.status_code == 200  # Should handle gracefully
        data = json.loads(response.data)
        assert 'module_info' in data 