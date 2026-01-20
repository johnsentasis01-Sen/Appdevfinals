# Django Blog Project - README

## Project Overview
This is a complete Django blog application based on the ERD diagram with 5 tables:
- **User** - Custom user model with roles (admin, author, reader)
- **Post** - Blog posts with title, content, author, and category
- **Comment** - User comments on posts
- **Category** - Post categories
- **Tag** - Post tags (many-to-many with Post through PostTag)
- **PostTag** - Junction table for Post-Tag relationship

## Features
✅ User authentication and authorization
✅ Create, read, update, delete (CRUD) operations for posts
✅ Comment system
✅ Category and tag filtering
✅ Search functionality
✅ Pagination
✅ Responsive Bootstrap 5 UI
✅ Admin interface with custom configurations

## Project Structure
```
itec90erd/
├── blog_project/          # Project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py            # Project URLs
│   ├── wsgi.py            # WSGI config
│   └── asgi.py            # ASGI config
├── blog/                  # Blog application
│   ├── __init__.py
│   ├── admin.py           # Admin configuration
│   ├── apps.py            # App configuration
│   ├── models.py          # Database models (5 tables)
│   ├── views.py           # View functions
│   ├── urls.py            # App URLs
│   └── forms.py           # Django forms
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   └── blog/              # Blog templates
│       ├── post_list.html
│       ├── post_detail.html
│       ├── post_form.html
│       ├── post_confirm_delete.html
│       ├── comment_confirm_delete.html
│       ├── category_list.html
│       ├── tag_list.html
│       └── user_posts.html
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 4. Run Development Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

### 5. Access Admin Panel
Visit: http://127.0.0.1:8000/admin/
Login with your superuser credentials.

## Database Models

### User Model
- username (CharField)
- email (EmailField)
- password (CharField)
- role (CharField) - Choices: admin, author, reader

### Post Model
- id (AutoField, PK)
- title (CharField)
- content (TextField)
- publish_date (DateTimeField)
- author_id (ForeignKey → User)
- category_id (ForeignKey → Category)

### Comment Model
- id (AutoField, PK)
- comment (TextField)
- date_posted (DateTimeField)
- user_id (ForeignKey → User)
- post_id (ForeignKey → Post)

### Category Model
- id (AutoField, PK)
- name (CharField)
- description (TextField)

### Tag Model
- id (AutoField, PK)
- name (CharField)

### PostTag Model (Junction Table)
- id (AutoField, PK)
- post_id (ForeignKey → Post)
- tag_id (ForeignKey → Tag)

## Usage

### Creating Content via Admin
1. Go to http://127.0.0.1:8000/admin/
2. Create some Categories
3. Create some Tags
4. Create Posts (assign author, category, and tags)
5. View your blog at http://127.0.0.1:8000/

### Creating Content via Frontend
1. Login to the site
2. Click "New Post" in the navigation
3. Fill in the form and submit
4. View, edit, or delete your posts

## URL Routes
- `/` - Post list (homepage)
- `/post/<id>/` - Post detail
- `/post/new/` - Create new post (login required)
- `/post/<id>/edit/` - Edit post (author/admin only)
- `/post/<id>/delete/` - Delete post (author/admin only)
- `/comment/<id>/delete/` - Delete comment (author/admin only)
- `/categories/` - Category list
- `/tags/` - Tag list
- `/user/<username>/` - User's posts
- `/admin/` - Admin panel

## Important Notes

⚠️ **Custom User Model**: This project uses a custom User model (`blog.User`). This is configured in `settings.py` with `AUTH_USER_MODEL = 'blog.User'`.

⚠️ **First Migration**: When running migrations for the first time, make sure to run `makemigrations` before `migrate`.

⚠️ **Secret Key**: The `SECRET_KEY` in `settings.py` is for development only. Change it in production!

⚠️ **Debug Mode**: `DEBUG = True` is set for development. Set to `False` in production.

## Next Steps
- Add user registration and login views
- Implement password reset functionality
- Add rich text editor for post content
- Add image upload for posts
- Implement post likes/favorites
- Add email notifications
- Deploy to production server

## Technologies Used
- Django 4.2+
- Bootstrap 5.3
- Bootstrap Icons
- SQLite (default database)

## License
This project is created for educational purposes.
