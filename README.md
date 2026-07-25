# Report Card — Django

A Django app for managing student report cards: departments, students, subjects, and per-subject marks, with authentication and a student listing view.

## Data model (`Report_Card` app)

- **`Department`** — academic department a student belongs to
- **`StudentID`** — unique ID record, one-to-one with a student
- **`Student`** — name, unique email, age, address, linked department and ID
- **`Subject`** — a course/subject name
- **`SubjectMarks`** — marks for a (student, subject) pair, protected by `unique_together` so a student can't have duplicate marks for the same subject

The models integrate **Faker**, making it easy to seed realistic demo data (names, emails, addresses) for testing.

## Features

- Register / login pages with a shared base template
- Students page listing records with their marks
- Full CRUD via the Django admin
- Ordered querysets and readable `__str__` output across all models

## Tech stack

- **Django** (app: `Report_Card`, project config in `core/core/`)
- **SQLite** for storage
- **Faker** for demo data

## Running locally

```bash
pip install django faker
cd core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` (admin at `/admin`).
