# SocialBook

SocialBook is a Django-based blogging and social platform where users can register, create and manage posts, build a profile with a picture, and follow other users.

## Features

- **User accounts** — registration, login/logout, and password reset via email
- **Profiles** — profile picture upload, editable username/email
- **Follow system** — follow and unfollow other users, view followers/following on your profile
- **Blog posts** — create, read, update, and delete posts (author-only edit/delete permissions)
- **Per-user post feed** — view all posts published by a specific user
- **Paginated home feed** — latest posts listed newest-first
- **Static pages** — About, Contact, and Interview Questions pages
- **Bootstrap 5 styled forms** via `django-crispy-forms`

## Tech Stack

- **Backend:** Django 6.0
- **Database:** MySQL (via PyMySQL)
- **Frontend:** Django Templates, HTML, CSS, Bootstrap 5
- **Forms:** django-crispy-forms + crispy-bootstrap5
- **Image handling:** Pillow

## Project Structure

```
ArticleProject/
├── ArticleProject/      # Project settings, root URLs, WSGI/ASGI
├── blog/                # Post model, views, and URLs
├── userapp/             # User profile, follow system, auth views
├── templates/            # HTML templates (blog/, userapp/)
├── static/               # Static assets (CSS, JS)
├── media/                 # Uploaded profile pictures
├── manage.py
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.10+
- MySQL server running locally (or accessible remotely)

### 1. Clone the repository

```bash
git clone https://github.com/manojpatra-dev1/SocialBook.git
cd SocialBook/ArticleProject
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

This project reads sensitive configuration (database credentials, Django secret key, and email settings) from environment variables rather than hardcoding them. Create a `.env` file in the `ArticleProject/` directory (and add it to `.gitignore`):

```env
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True

DB_NAME=article_db
DB_USER=root
DB_PASSWORD=your-db-password
DB_HOST=localhost
DB_PORT=3306

EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

Then load them in `settings.py` using [`python-decouple`](https://pypi.org/project/python-decouple/) or [`django-environ`](https://pypi.org/project/django-environ/), for example:

```python
import environ

env = environ.Env()
environ.Env.read_env(BASE_DIR / ".env")

SECRET_KEY = env("DJANGO_SECRET_KEY")
DEBUG = env.bool("DJANGO_DEBUG", default=False)

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST", default="localhost"),
        "PORT": env("DB_PORT", default="3306"),
    }
}

EMAIL_HOST_USER = env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")
```

>  **Security note:** The current `settings.py` in this repo has a hardcoded `SECRET_KEY`, database password, and Gmail app password. Before deploying or making this repo public, move these to environment variables, rotate the exposed credentials (especially the Gmail app password and DB password), and add `.env` to `.gitignore`.

### 4. Create the MySQL database

```sql
CREATE DATABASE article_db;
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Key URLs

| Path | Description |
|---|---|
| `/` | Home feed (all posts) |
| `/post/create/` | Create a new post |
| `/post/<id>/detail/` | View a single post |
| `/post/<id>/update/` | Edit a post (author only) |
| `/post/<id>/delete/` | Delete a post (author only) |
| `/user/register/` | Register a new account |
| `/user/login/` | Log in |
| `/user/logout/` | Log out |
| `/user/profile/` | View/edit your profile, followers, and following |
| `/user/follow/<username>/` | Follow a user |
| `/admin/` | Django admin |

## Roadmap / Ideas

- [ ] Add an `unfollow` URL route (the view already exists in `userapp/views.py`)
- [ ] Add likes/comments on posts
- [ ] Add search functionality
- [ ] Write test coverage for `blog` and `userapp`
- [ ] Add `.gitignore` for `.idea/`, `__pycache__/`, and `media/`

## Contributing

Contributions are welcome. Please open an issue or submit a pull request.

## License

No license has been specified yet. Consider adding one (e.g. MIT) if you want others to reuse this code.
