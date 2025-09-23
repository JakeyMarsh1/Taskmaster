# Taskmaster

A simple task manager built with Django. It includes a `tasks` app with Category and Task models, Bootstrap 5 UI, crispy-forms for form styling, and PostgreSQL via a `DATABASE_URL` in `env.py`.

## What was done (quick reflection)

1. Project setup
   - Created virtual environment and installed Django
   - Started project in current folder: `django-admin startproject taskmaster .`
   - Created app: `python manage.py startapp tasks`
   - Registered app in `INSTALLED_APPS`

2. Secrets and configuration
   - Installed `python-dotenv` initially, then switched to assignment-required `env.py`
   - Added `env.py` with `DJANGO_SECRET_KEY` and `DATABASE_URL`
   - In `taskmaster/settings.py`, imported: `from env import DJANGO_SECRET_KEY, DATABASE_URL`
   - Set `SECRET_KEY = DJANGO_SECRET_KEY`

3. Database
   - Installed `dj-database-url`
   - Configured database using `DATABASE_URL`:
     ```python
     import dj_database_url
     DATABASES = { 'default': dj_database_url.parse(DATABASE_URL) }
     ```
   - Installed PostgreSQL driver (psycopg/psycopg2-binary). Final requirements pin uses `psycopg2==2.9.10` for compatibility.

4. Models
   - `Category`: `name` (CharField 50, unique)
   - `Task`: `title` (CharField 100), `due_date` (DateField), `completed` (BooleanField default False), `category` (FK to Category, on_delete=CASCADE)
   - Ran migrations: `python manage.py makemigrations && python manage.py migrate`

5. Admin and superuser
   - Created a superuser: `python manage.py createsuperuser` (if not yet done)

6. URLs and views
   - `tasks/urls.py` with home route
   - Project `urls.py` includes `tasks.urls` at root
   - `home` view renders `tasks/index.html`, lists to-do and done tasks, and handles POST form submissions to create tasks

7. Forms
   - `TaskForm` (ModelForm) with fields: title, due_date (HTML date widget), category
   - Added crispy forms and Bootstrap 5 pack:
     - `INSTALLED_APPS`: `crispy_forms`, `crispy_bootstrap5`
     - Settings:
       ```python
       CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
       CRISPY_TEMPLATE_PACK = "bootstrap5"
       ```
   - In `tasks/templates/tasks/index.html` used:
     ```django
     {% load crispy_forms_tags %}
     {{ form|crispy }}
     ```

8. Templates
   - Using app templates at `tasks/templates/tasks/index.html`
   - Bootstrap 5 and Font Awesome included via CDN
   - Page displays two tables: To do and Done

9. Static files
   - Custom CSS at `static/css/style.css` and loaded with `{% load static %}` + `<link rel="stylesheet" href="{% static 'css/style.css' %}">`
   - Development: `STATIC_URL = 'static/'` and `STATICFILES_DIRS = [BASE_DIR / 'static']`
   - Production collection: set `STATIC_ROOT` (e.g., `BASE_DIR / 'staticfiles'`) and run `python manage.py collectstatic`

10. Running locally
    ```bash
    # Activate venv
    .\venv\Scripts\Activate

    # Install deps
    pip install -r requirements.txt

    # Apply migrations
    python manage.py migrate

    # Run dev server
    python manage.py runserver
    ```

## File map (key paths)
- Settings: `taskmaster/settings.py`
- App: `tasks`
  - Models: `tasks/models.py`
  - Forms: `tasks/forms.py`
  - Views: `tasks/views.py`
  - URLs: `tasks/urls.py`
  - Templates: `tasks/templates/tasks/index.html`
- Static: `static/css/style.css`
- Secrets: `env.py` (not committed)

## Notes / Next steps
- Add CRUD actions for tasks (toggle complete, delete)
- Add unique constraint and admin for `Category`
- Consider per-user ownership for tasks & categories
- Add tests for forms and views
- Configure `ALLOWED_HOSTS` and `DEBUG` for deployment
