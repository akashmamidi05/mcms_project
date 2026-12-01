# Municipal Complaint Management System (MCMS)

A Django web application for citizens to register, submit, and track municipal complaints, with staff workflows for assignment and status updates.

## Features
- Citizen registration, login, logout, and email verification using one-time codes (OTP)
- Complaint submission with optional image attachment
- Citizen dashboard and complaint history
- Staff complaint queue and status updates
- Department categorisation and Django admin
- Django session authentication and CSRF protection

## Stack
- Python 3.11+
- Django 5.2
- SQLite for local development
- HTML, CSS, Bootstrap 5

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations complaints
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/. Create at least one Department in Django admin before submitting a complaint.

## Email OTP configuration
By default, OTP emails are printed to the terminal for local development. Configure SMTP using environment variables:
- EMAIL_HOST
- EMAIL_PORT (default 587)
- EMAIL_HOST_USER
- EMAIL_HOST_PASSWORD
- EMAIL_USE_TLS (default true)
- DEFAULT_FROM_EMAIL

Never commit real credentials or Django's production secret key. Set DJANGO_SECRET_KEY, DJANGO_DEBUG=False, and DJANGO_ALLOWED_HOSTS in production.

## Authentication overview
Django's built-in user model stores password hashes (not plaintext passwords). Registration creates an inactive account and sends a time-limited email OTP. A valid OTP activates the account; login then uses Django's session authentication. Session cookies use Django's HttpOnly and SameSite defaults. Logout invalidates the session.

## Project structure
- config/: Django project configuration
- complaints/: authentication, OTP, complaint and staff workflows
- templates/: server-rendered HTML templates
- media/: uploaded complaint images (local development only)
- manage.py: Django management entrypoint

## Important
This is a learning/demo project generated from scratch. It has not yet been run through an end-to-end test suite. Before production deployment, add automated tests, HTTPS, production secret management, a production database, upload validation and object storage, OTP rate limiting, monitoring, backups, and a privacy/retention policy. Do not use the development settings as-is in production.
