# Little Artist Kit (Django)
A tiny art app: draw on canvas, upload images, share public gallery, and manage your own artwork.

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser  # optional
python manage.py runserver
```

Open http://127.0.0.1:8000

## Features
- HTML5 Canvas drawing (save to server)
- Upload images (JPG/PNG)
- Public Gallery + My Art
- Simple auth (signup/login/logout)
- SQLite + Pillow
