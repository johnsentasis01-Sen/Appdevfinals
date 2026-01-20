@echo off
echo ========================================
echo Django Blog Project - Setup Script
echo ========================================
echo.

echo Step 1: Installing dependencies...
pip install -r requirements.txt
echo.

echo Step 2: Creating database migrations...
python manage.py makemigrations
echo.

echo Step 3: Applying migrations...
python manage.py migrate
echo.

echo Step 4: Creating superuser...
echo Please enter your admin credentials:
python manage.py createsuperuser
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the development server, run:
echo     python manage.py runserver
echo.
echo Then visit: http://127.0.0.1:8000/
echo Admin panel: http://127.0.0.1:8000/admin/
echo.
pause
