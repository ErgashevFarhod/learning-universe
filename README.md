# Learning Universe

**An interactive course website for teaching backend development from zero: HTML → CSS → Python → OOP → Django.**

I teach backend development at a learning center in Uzbekistan. My students speak Russian or Uzbek, and most of them have never written a line of code. Good material exists on the internet, but it is scattered, mostly in English, and often too fast for a beginner. So I built one place where every topic is explained in small steps, with something to click, run, or change on every screen.

Everything is available in **Russian and Uzbek**.

![Home page](docs/screenshots/home.jpg)

## What it looks like

### Lesson 00: how the internet works
The free trial lesson follows one click on a "Buy book" button: the request goes to DNS and the server, and the page comes back to the browser. Every screen has a small interactive model, and at the end students write their first HTML page.

![The whole path of a request, step by step](docs/screenshots/intro-journey.jpg)

### HTML and CSS: write code, compare with the sample
Students write HTML and CSS in a real code editor and see their result next to the sample. Each lesson has practice tasks and different homework tasks, and they only use what has already been taught.

![CSS homework: sample on the left, the student's result on the right](docs/screenshots/css-task.jpg)

### Python: code with step-by-step explanations
Each example has checked output and a numbered explanation next to it. Python runs right in the browser ([Pyodide](https://pyodide.org)), so students do not need to install anything to start.

![Python lesson: code, output and explanations](docs/screenshots/python-lesson.jpg)

### Django: see the chain before writing it
Before students write any code, they click through how Django finds a page: browser → `config/urls.py` → `courses/urls.py` → `views.py` → template.

![Django lesson: the URL chain](docs/screenshots/django-chain.jpg)

## What is inside

| Part | Content |
|---|---|
| HTML | Lesson 00 (open to everyone), lessons, a reference, practice and homework |
| CSS | 10 lessons, 20 task pages with visual samples, a reference |
| Python | 23 lessons before OOP, tasks with teacher solutions, a reference |
| OOP | 5 lessons, tasks with step-by-step instructions |
| Django | Lessons in progress |

For teachers:
- **Presentation and notes modes** for every lesson.
- **Teacher solutions**, hidden from students.
- **Homework export** to Word or Google Docs, with sample pictures included.
- **Invite-only accounts**: the teacher sends a one-time link, and the student picks a nickname and a password.

## Tech stack

- **Frontend:** React 19, TypeScript, Vite, CodeMirror.
- **Backend:** Django 5.2. The REST API is written by hand without DRF, with sessions and CSRF.
- **Database:** PostgreSQL. SQLite works for local use and small demos.
- **Python in the browser:** Pyodide, bundled locally with no CDN.
- **Tests:** Django tests and Vitest.

Lesson content is stored as Python data in `backend/learning/content/` and installed into the database with management commands. Teachers can then edit it in the Django admin.

## Run locally

You need Python 3.12+ and Node.js 20.19+ or 22.12+.

```sh
python3.12 -m venv backend/.venv
backend/.venv/bin/python -m pip install -r backend/requirements.txt
npm ci --prefix frontend
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py migrate
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py createsuperuser
```

Start the two servers in two terminals:

```sh
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
npm run dev --prefix frontend -- --port 5173
```

Then open http://127.0.0.1:5173/.

A new database starts empty. The commands that install lessons and tasks for each subject are in [README.ru.md](README.ru.md) (in Russian).

## Project status

This is a working tool that I use in real classes. It is still growing: the Django part is being rewritten, and Bulma is not finished yet. Progress notes are in [docs/PROGRESS.md](docs/PROGRESS.md), and architecture notes are in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

The project was built together with AI coding assistants (Codex, then Claude). I designed the course, wrote and checked the teaching approach, and reviewed every lesson in the browser.

---

Questions and ideas are welcome in Issues. If this project helps you teach or learn, a ⭐ is appreciated.
