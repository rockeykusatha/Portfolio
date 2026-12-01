# Django Portfolio

A dynamic portfolio. All content (name, roles, about, skills, projects, experience, social links) is stored in the database and edited from the Django admin. Contact form messages are saved and visible in the admin too.

## Run it

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations core
python manage.py migrate
python manage.py seed           # starter content, edit later in admin
python manage.py createsuperuser
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/ (edit Profile, Skills, Projects, Experience, read Contact messages)

## Customize

- Colors and fonts: CSS variables at the top of `static/css/style.css`.
- Hero name animation: `.char` rules in the CSS and the "Animated name" block in `static/js/main.js`.
- Upload a profile photo, CV and project screenshots from the admin.

## Before deploying

Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` and `DJANGO_ALLOWED_HOSTS`, then run `python manage.py collectstatic`. Serve media files with your web server.
