Task Manager - Django (Bootstrap + SQLite)
----------------------------------------

Quick start:
1. Create a virtualenv and activate it:
   python -m venv venv
   source venv/bin/activate   (Linux/macOS)
   venv\Scripts\activate    (Windows)

2. Install requirements:
   pip install -r requirements.txt

3. Run migrations and create superuser:
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser   (optional for admin)

4. Run development server:
   python manage.py runserver
   Open http://127.0.0.1:8000/

Notes:
- DEBUG is True in settings.py for development. Replace SECRET_KEY and set DEBUG=False in production.
- Uses SQLite by default; no DB setup needed.
