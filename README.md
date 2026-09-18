# Django blog tutorial

A small blog from a September 2019 Django workshop. The project is a
Django Girls-style tutorial app: list posts, read a post, and create or
edit posts after logging in.

## Install

Requires Python 3.10 or newer. Django 5.2 does not install on older Pythons.

```bash
python3 -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/. Admin is at `/admin/`. New and edit
routes require a logged-in user.

## Tests

```bash
python manage.py test
```

## Notes

- `SECRET_KEY` can be overridden with `DJANGO_SECRET_KEY`.
- `DEBUG` is on by default for local use. Set `DJANGO_DEBUG=0` to turn it off.
- Django is pinned to **5.2.17** (current 5.2 LTS) to clear the old 2.2
  security advisories.

## Dependencies

- `Django==5.2.17`
