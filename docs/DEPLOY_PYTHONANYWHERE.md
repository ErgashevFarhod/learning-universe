# Demo deploy on PythonAnywhere (free)

For the owner and 3 teachers only (show and teach lessons, download homework). No students yet.
Address: https://ef7ai.pythonanywhere.com (account EF7AI). Later: the director's server.

## Layout on the server
- Code: `~/learning-universe` (git clone of the private repo through a read-only deploy key).
- Database: `~/learning-universe/backend/local.sqlite3` (uploaded once from the owner's computer; not in Git).
- Built site: `~/learning-universe/frontend/dist` (built locally with `npx vite build`, uploaded as a zip; not in Git).
- Virtualenv: `~/.virtualenvs/lu` (`pip install -r backend/requirements.txt`).

## Web tab
- Source code: `/home/EF7AI/learning-universe/backend`, virtualenv `/home/EF7AI/.virtualenvs/lu`.
- Static files: `/static/` → `backend/staticfiles` (after `collectstatic`), `/assets/` → `frontend/dist/assets`,
  `/vendor/` → `frontend/dist/vendor`, `/python-runtime/` → `frontend/dist/python-runtime`.
- Force HTTPS: on.
- WSGI file sets: `DJANGO_SECRET_KEY` (random, only on the server), `DJANGO_ALLOWED_HOSTS=ef7ai.pythonanywhere.com`,
  `DJANGO_CSRF_TRUSTED_ORIGINS=https://ef7ai.pythonanywhere.com`, `LU_SQLITE=1`, `DJANGO_SSL_REDIRECT=0`,
  `FRONTEND_DIST=/home/EF7AI/learning-universe/frontend/dist`, then `sys.path` + `config.wsgi`.

## Updating
- Code: Bash console → `cd ~/learning-universe && git pull` → `migrate` → Reload in the Web tab.
- Site (frontend) changes: rebuild locally and upload the new dist zip.
- Lesson changes: run the same update command on the server. Do not replace the whole database: accounts created on the server would be lost.
- Free plan: press «Run until 1 month from today» in the Web tab once a month (first deadline 2027-01-01; monthly calendar reminder on the 28th).

## Live since 2026-12-01
- https://ef7ai.pythonanywhere.com — Python 3.12, venv `~/.virtualenvs/lu`, env file `~/.lu_env` (+ `~/.lu_secret`), read-only deploy key on GitHub. Console commands: `source ~/.lu_env && cd ~/learning-universe/backend && ~/.virtualenvs/lu/bin/python manage.py …`.
- WSGI env also needs `FRONTEND_ORIGIN=https://ef7ai.pythonanywhere.com` (full invite links in admin).
