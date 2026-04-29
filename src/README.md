# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Token-based login/logout authentication
- Role-based access control (student, teacher, admin)
- Protected sign-up/unregister actions with 401/403 responses

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Run the application:

   ```
   python app.py
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/auth/login`                                                     | Login and receive a bearer token                                    |
| GET    | `/auth/me`                                                        | Get current authenticated user                                      |
| POST   | `/auth/logout`                                                    | Invalidate current bearer token                                     |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity (requires auth)                             |
| DELETE | `/activities/{activity_name}/unregister?email=student@...`       | Remove participant (teacher/admin only)                             |

## Demo Credentials

- `student@mergington.edu` / `student123`
- `teacher@mergington.edu` / `teacher123`
- `admin@mergington.edu` / `admin123`

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
