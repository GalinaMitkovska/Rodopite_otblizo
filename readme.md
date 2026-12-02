
# Родопите отблизо (Rodopite otblizo)

A Django web application dedicated to exploring the Rhodope Mountains in Bulgaria. The platform brings together tourist destinations, accommodation options, local producers and travel stories in one place.

## Project Overview

Rodopite otblizo is a web platform that helps users discover interesting places in the Rhodope Mountains, find accommodation, explore local producers and share travel experiences.

The project is developed with Django and Django REST Framework as an individual project for the Django Advanced course at SoftUni.

## Main Features

- User registration, login and logout.
- Extended user model and user profiles.
- User groups and role-based permissions.
- Browse and search tourist destinations.
- Create, edit and delete destinations.
- Save favourite destinations.
- Browse accommodation options.
- Create, edit and delete accommodation listings.
- Explore local producers and their products.
- Create and share travel stories.
- Like travel stories.
- REST API for tourist destinations.
- Asynchronous email notifications using Celery.
- Responsive interface built with Bootstrap.
- Custom error pages (404 and 500).

## Project Structure

The project contains five Django applications:

### accounts
- Custom user model (`AppUser`).
- User profiles (`UserProfile`).
- Authentication and user management.
- Favourite destinations.
- User groups and permissions.

### destinations
- Tourist destinations in the Rhodope Mountains.
- Destination categories and difficulty levels.
- Destination search and management.
- REST API and serializers.
- Custom template filters and template tags.

### accommodations
- Accommodation listings.
- Capacity and pricing information.
- Relationships with nearby destinations.
- Accommodation management.

### producers
- Local producers and craftsmen.
- Product categories and locations.
- Producer information and management.

### community
- Travel stories.
- Story likes.
- Asynchronous email notifications using Celery.

## Technologies

- Python 3.12
- Django 6.1
- Django REST Framework
- SQLite (local development)
- PostgreSQL (deployment configuration)
- Celery
- Redis
- Gunicorn
- WhiteNoise
- Pillow
- Bootstrap
- HTML and CSS

## Requirements

- Python 3.12 or newer compatible Python version.
- pip
- Git

## Installation

### 1. Clone the repository

```bash
git clone <https://github.com/GalinaMitkovska/Rodopite_otblizo>
cd Rodopite_otblizo
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_ENGINE=django.db.backends.sqlite3

CELERY_TASK_ALWAYS_EAGER=True
```

For PostgreSQL, configure the following variables:

```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=5432
```

Never commit your real `.env` file or secret credentials to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Collect static files

```bash
python manage.py collectstatic --noinput
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## REST API

The project includes a REST API for tourist destinations, implemented with Django REST Framework.

API functionality includes:
- Serializers for destination data.
- API views for accessing destination information.
- Read-only access for unauthenticated users and authenticated access according to the configured permissions.

The API endpoint can be accessed through the destination API URL configured in the project.

## Asynchronous Tasks

Celery is integrated into the community application to handle email notifications when a new travel story is published.

The application uses Redis as the message broker.

For local asynchronous execution, Redis and a Celery worker must be running.

Example worker command:

```bash
celery -A rodopite_otblizo worker -l info
```

For demonstration and development, Celery can also be configured to execute tasks eagerly.

## Testing

The project includes automated tests for application functionality.

Run the test suite with:

```bash
python manage.py test
```

## Static and Media Files

- Static files are served using WhiteNoise.
- User-uploaded media files are stored in the `media/` directory during local development.

## Deployment

The project is prepared for deployment using environment-based configuration.

Deployment settings include:
- Gunicorn as the WSGI server.
- WhiteNoise for static files.
- PostgreSQL database configuration.
- Environment variables for sensitive settings.
- Redis configuration for Celery.

The deployment environment must provide the appropriate database and environment variables.

## Author

Developed as an individual Django Advanced course project at SoftUni.

## Repository

GitHub: <https://github.com/GalinaMitkovska/Rodopite_otblizo>
