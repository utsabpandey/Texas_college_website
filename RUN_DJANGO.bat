@echo off
cd /d "%~dp0"
if not exist "db.sqlite3" (
  echo First-time setup: running migrations...
  python manage.py migrate
  echo.
  echo Create a staff user for admin and announcements CRUD:
  python manage.py createsuperuser
  echo.
)
echo Starting Django at http://127.0.0.1:8000/
echo Press Ctrl+C to stop.
echo.
python manage.py runserver
pause
