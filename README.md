# PWD Blog – Advanced Django Project

A feature-rich Persian web developers blog built with **Django** and **Django REST Framework**.

This project provides a complete blogging platform with RESTful APIs, JWT authentication, background task processing, caching, and Docker-based development and deployment preparation.

## Features

- Blog posts with category-based organization
- User registration, authentication, and profile management
- RESTful API using Django REST Framework
- JWT authentication
- API documentation with Swagger and Redoc
- Post search, filtering, and pagination
- Redis caching
- Background task processing with Celery
- PostgreSQL database support
- Load testing with Locust
- Nginx reverse proxy
- Gunicorn application server
- Docker and Docker Compose configurations
- Separate staging and production configurations
- Automated testing and CI with GitHub Actions
- Blog post seeding management command

## Tech Stack

- **Backend:** Python, Django
- **API:** Django REST Framework, Simple JWT
- **Database:** SQLite, PostgreSQL
- **Caching & Background Tasks:** Redis, Celery
- **Web Server:** Gunicorn, Nginx
- **Containerization:** Docker, Docker Compose
- **Testing:** Pytest, Locust
- **CI:** GitHub Actions

## Project Structure

```text
PWD-blog-django-advanced/
├── core/
│   ├── accounts/
│   ├── blog/
│   ├── core/
│   └── website/
├── nginx/
├── locust/
├── docker-compose.yml
├── docker-compose-stag.yml
├── docker-compose-prod.yml
├── Dockerfile
└── requirements.txt
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/MR-Eiliya/PWD-blog-django-advanced.git
cd PWD-blog-django-advanced
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure environment variables in the appropriate `.env` file.

5. Run database migrations:

```bash
cd core
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

## Docker & Deployment Preparation

The project includes separate Docker Compose configurations for staging and production environments.

These configurations provide services such as:

- Django with Gunicorn
- PostgreSQL
- Redis
- Celery
- Nginx

**Note:** The project has been prepared for deployment, but has not been deployed to a live production server.

## API Documentation

API documentation is available through:

- Swagger: `/swagger/`
- Redoc: `/redoc/`

## Load Testing

Locust is integrated for load testing and performance evaluation.

## Author

**Iliya Sharifi**

GitHub: [MR-Eiliya](https://github.com/MR-Eiliya)

---

Developed as an advanced Django educational project.
