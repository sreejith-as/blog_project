# BlogProject

[![Django](https://img.shields.io/badge/Django-5.2.1-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-orange.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive Django-based blogging platform featuring user authentication, profile management, blog posts with image uploads, commenting system, search functionality, and a custom admin panel for staff users.

## Features

### User Management
- User registration and authentication
- Profile management with bio, contact info, and profile pictures
- Public user profiles with post listings
- Password reset functionality

### Blog Functionality
- Create, read, update, and delete blog posts
- Image uploads for blog posts
- Rich text content support
- Comment system on posts (add, edit, delete comments)
- Search functionality for users and posts

### Admin Panel
- Custom admin dashboard for staff users
- User management (edit, delete, block/unblock users)
- Post moderation (edit, delete posts)
- Separate interface for administrators

### Additional Features
- Responsive design with base templates
- Media file handling (images for profiles and posts)
- AJAX validation for username and email during registration
- Dynamic base template switching based on user role

## How to Run

### Prerequisites
- Python 3.x
- pip (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd blogproject
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for accessing Django admin):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Register a new account or log in
   - Staff users can access the custom admin panel at `/adminpanel/`

### Default Credentials
- Create your own users through the registration form
- For Django admin access, use the superuser created in step 5

## Project Structure

```
blogproject/
├── blogproject/              # Main Django project directory
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py
│   └── __pycache__/
├── accounts/                 # User accounts app
│   ├── migrations/
│   ├── templatetags/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py            # UserProfile model
│   ├── tests.py
│   ├── urls.py
│   └── views.py             # Registration, profile, public profiles
├── blog/                     # Blog functionality app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py            # BlogPost and Comment models
│   ├── tests.py
│   ├── urls.py
│   └── views.py             # CRUD for posts, comments, search
├── comments/                 # Comments app (currently unused)
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── customadmin/              # Custom admin panel app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py             # Admin dashboard, user/post management
├── media/                    # Uploaded media files
│   ├── post_images/         # Blog post images
│   └── profile_pics/        # User profile pictures
├── static/                   # Static files (CSS, JS, images)
├── templates/                # HTML templates
│   ├── accounts/            # Account-related templates
│   ├── blog/                # Blog-related templates
│   ├── customadmin/         # Admin panel templates
│   ├── admin_base.html      # Base template for admin users
│   └── base.html            # Base template for regular users
├── db.sqlite3               # SQLite database
├── manage.py                # Django management script
└── README.md                # This file
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
