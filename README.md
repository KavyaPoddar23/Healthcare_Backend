# 🏥 Healthcare Backend API

A Django REST Framework backend for managing patients, doctors, and their assignments with JWT authentication and PostgreSQL.

## Tech Stack
Python, Django, Django REST Framework, SimpleJWT, PostgreSQL

## Setup

git clone https://github.com/KavyaPoddar23/Healthcare_Backend.git
cd healthcare-backend
python -m venv venv && venv\Scripts\activate
pip install django djangorestframework djangorestframework-simplejwt psycopg2-binary python-dotenv

Create a .env file:

SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

python manage.py migrate
python manage.py runserver

## API Endpoints

| Method       | Endpoint                        | Description               |
|--------------|---------------------------------|---------------------------|
| POST         | /api/auth/register/             | Register                  |
| POST         | /api/auth/login/                | Login (returns JWT)       |
| GET/POST     | /api/patients/                  | List / Add patients       |
| GET/PUT/DELETE | /api/patients/<id>/           | Patient detail            |
| GET/POST     | /api/doctors/                   | List / Add doctors        |
| GET/PUT/DELETE | /api/doctors/<id>/            | Doctor detail             |
| GET/POST     | /api/mappings/                  | List / Assign doctor      |
| GET          | /api/mappings/<patient_id>/     | Doctors for a patient     |
| DELETE       | /api/mappings/delete/<id>/      | Remove mapping            |

All endpoints except register/login require: Authorization: Bearer <token>
