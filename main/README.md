# Habit Tracker Web Application

## Distinctiveness and Complexity: Why you believe your project satisfies the distinctiveness and complexity requirements

This project, a personalized Habit Tracker web application, is distinct and complex because it extends beyond standard baseline web applications by implementing robust user authentication, data isolation, and dynamic interactive capabilities tailored to individual user sessions. Rather than acting as a simple static site or generic task list, this application securely handles user accounts using Django's built-in authentication system. This ensures that every habit created, viewed, completed, or deleted is strictly isolated and bound exclusively to the authenticated user currently logged into the session.

The technical complexity of the project is further demonstrated through relational database mapping, custom URL routing parameters, and dynamic state management. The database architecture utilizes relational foreign keys to link individual habits directly to Django's user model, ensuring strict data privacy and structural integrity. Additionally, the application integrates secure decorators, dynamic status toggling, and structured controller logic, making it structurally comprehensive while satisfying the core project requirements.

## What’s Contained in Each File Created

### Project Level (`final_project/`)
- **`settings.py`**: Configures project settings, installed applications, middleware, database parameters, static files, and authentication routing paths.
- **`urls.py`**: Handles project-level URL configuration, mapping the admin interface and routing traffic to the main application app.
- **`wsgi.py` / `asgi.py`**: Provides entry points for web servers to serve the application locally and in production environments.

### App Level (`main/`)
- **`models.py`**: Defines the `Habit` database model, outlining fields such as user ownership, title, description, and completion status.
- **`views.py`**: Houses the core controller logic that handles user registration, dashboard rendering, habit creation, habit deletion, and completion state toggling.
- **`urls.py`**: Defines the local URL patterns for the application, connecting web endpoints to their respective view functions.
- **`admin.py`**: Registers models with the Django administration interface for administrative database management.
- **`apps.py`**: Contains configuration settings for the main application app.

### Templates (`main/templates/`)
- **`dashboard.html`**: The primary user interface showing a user's active habits, completion status indicators, toggle controls, delete options, and navigation links.
- **`create_habit.html`**: A form template allowing users to input and submit details for new habits.
- **`registration/login.html`**: The authentication template that renders the user login form and handles sign-in errors.
- **`registration/register.html`**: The registration template providing a sign-up interface for new users to create accounts.

## How to Run Your Application

1. Open your terminal or workspace inside the project's root directory (`final_project`).
2. Install the required Python packages using the requirements file:
   ```bash
   pip install -r requirements.txt