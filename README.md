# quote

A small Django REST Framework backend that returns a list of quotes from an API endpoint.

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Project Structure

- `backend/core/manage.py` - Django command runner.
- `backend/core/core/` - Django project settings and URLs.
- `backend/core/quoteback/` - Quote API app.
- `backend/core/quoteback/views.py` - API view that returns quote data.

## Run Locally

```bash
cd backend/core
python -m pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

Then open the configured quote API route from `quoteback/urls.py`.

## Notes

The current API returns an in-memory list of quotes from `QuotesApiView`.
