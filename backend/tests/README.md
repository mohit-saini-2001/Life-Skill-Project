# API Tests for Life Skills Application

This directory contains comprehensive pytest tests for all the APIs in the Life Skills Application.

## Test Structure

The tests are organized into the following files:

- `conftest.py` - Pytest configuration and fixtures
- `test_authorization.py` - Tests for login and signup APIs
- `test_student_dashboard.py` - Tests for student dashboard and task management APIs
- `test_parent_dashboard.py` - Tests for parent dashboard and task approval APIs
- `test_learning_modules.py` - Tests for learning module information APIs

## Test Coverage

### Authorization APIs (`/auth/*`)
- **Login API** (`POST /auth/login`)
  - Successful student login
  - Successful parent login
  - Invalid credentials
  - Non-existent user
  - Missing data
  - Invalid role

- **Signup API** (`POST /auth/signup`)
  - Successful student registration
  - Duplicate email handling
  - Parent role restriction
  - Invalid role handling
  - Missing required fields
  - Invalid date format

### Student Dashboard APIs (`/student/*`)
- **Dashboard API** (`GET /student/dashboard/{student_id}`)
  - Dashboard data retrieval
  - Date-specific dashboard
  - Non-existent student handling

- **Task Management APIs**
  - Create new task (`POST /student/task/{student_id}`)
  - Update task name (`PATCH /student/task/{task_id}`)
  - Complete task (`PATCH /student/task/{task_id}`)
  - Delete task (`DELETE /student/task/{task_id}`)

- **Mood Tracking API** (`POST /student/mood/{student_id}`)
  - Add mood entry
  - Invalid mood handling
  - Missing data handling

- **Notes API** (`POST /student/notes/{student_id}`)
  - Add student note
  - Missing data handling

### Parent Dashboard APIs (`/parent/*`)
- **Dashboard API** (`GET /parent/dashboard/{parent_id}`)
  - Parent dashboard with multiple students
  - Date-specific dashboard
  - No students scenario
  - Non-existent parent handling

- **Task Approval API** (`PATCH /parent/task/{task_id}/approve`)
  - Approve task completion
  - Reject task approval
  - Non-existent completion handling
  - Different date handling
  - String date format handling

### Learning Modules APIs (`/learning-modules/*`)
- **Module Information API** (`GET /learning-modules/student/{student_id}`)
  - Module information retrieval
  - Lessons inclusion
  - Student progress tracking
  - Student notes
  - Complete scenario testing

## Running the Tests

### Prerequisites
1. Install test dependencies:
   ```bash
   pip install -r tests/requirements-test.txt
   ```

2. Ensure you have the main application dependencies installed:
   ```bash
   pip install -r requirements.txt
   ```

### Running All Tests
```bash
# From the backend directory
python -m pytest tests/ -v

# Or use the test runner script
python tests/run_tests.py
```

### Running Specific Test Files
```bash
# Test only authorization APIs
python -m pytest tests/test_authorization.py -v

# Test only student dashboard APIs
python -m pytest tests/test_student_dashboard.py -v

# Test only parent dashboard APIs
python -m pytest tests/test_parent_dashboard.py -v

# Test only learning modules APIs
python -m pytest tests/test_learning_modules.py -v
```

### Running Specific Test Classes
```bash
# Test only login functionality
python -m pytest tests/test_authorization.py::TestLoginApi -v

# Test only task management
python -m pytest tests/test_student_dashboard.py::TestStudentTasks -v
```

### Running with Coverage
```bash
python -m pytest tests/ --cov=. --cov-report=html --cov-report=term
```

## Test Fixtures

The tests use several fixtures defined in `conftest.py`:

- `app` - Flask application instance
- `client` - Test client for making requests
- `db_session` - Database session for test data
- `sample_student` - Sample student account
- `sample_parent` - Sample parent account
- `sample_category` - Sample task category
- `sample_task` - Sample task
- `sample_module` - Sample learning module
- `auth_headers_student` - Authentication headers for student
- `auth_headers_parent` - Authentication headers for parent

## Test Database

Tests use an in-memory SQLite database that is created and destroyed for each test, ensuring test isolation. The database is configured in the `app` fixture in `conftest.py`.

## Expected Test Results

When all tests pass, you should see output similar to:
```
============================= test session starts ==============================
platform linux -- Python 3.8.10, pytest-7.4.3, pluggy-1.3.0
rootdir: /path/to/backend
plugins: cov-4.1.0, mock-3.12.0, flask-1.3.0
collected 45 tests

test_authorization.py::TestLoginApi::test_login_success_student PASSED
test_authorization.py::TestLoginApi::test_login_success_parent PASSED
...
============================== 45 passed in 12.34s ==============================
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're running tests from the `backend` directory
2. **Database Errors**: Ensure SQLite is available and the test database can be created
3. **JWT Errors**: Check that JWT configuration is properly set up in test environment

### Debug Mode
To run tests with more verbose output:
```bash
python -m pytest tests/ -v -s --tb=long
```

## Adding New Tests

When adding new API endpoints, follow these patterns:

1. Create a new test file or add to existing one
2. Use the provided fixtures for database and client setup
3. Test both success and failure scenarios
4. Include edge cases and error conditions
5. Verify database state changes where applicable 