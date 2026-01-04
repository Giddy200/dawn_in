DawnIn is a production-ready RESTful API built with Django and Django REST Framework (DRF). This system provides a secure environment for users to manage their personal task lists with granular control over status and priority.

 Project Overview
 
This API fulfills the following requirements:Full CRUD: Create, Read, Update, and Delete functionality for both Users and Tasks.Status Management: Dedicated logic to mark tasks as complete or incomplete.Secure Ownership: Implementation of Django ORM filters to ensure users only access their own data.Custom Authentication: A custom User model using email as the primary identifier.

 Technical StackFramework: Django 5.xAPI Toolkit: Django REST Framework (DRF)Database: SQLite (Dev) / PostgreSQL (Production)Deployment: Heroku / PythonAnywhere Features & Requirements1. User & Task CRUDThe API implements Generic Class-Based Views for efficient data handling:Users: Registration and profile management with unique email constraints.Tasks: Title, description, priority (Low/Medium/High), and status tracking.

2. Status UpdatesUsers can toggle task completion via PATCH requests to the task detail endpoint, specifically updating the status field to DONE.

3. Database InteractionsAll interactions are handled via the Django ORM, utilizing TextChoices for status and priority to maintain data integrity. 
API Endpoints
Method Endpoint Description
POST  /api/users/ Create a new User account
GET   /api/tasks/ List all tasks for the logged-in user
POST /api/tasks/  Create a new taskGET/api/tasks/{id}/Retrieve a specific task
PATCH/api/tasks/{id}/Mark task as complete/incomplete
DELETE /api/tasks/ {id}/Delete a task
