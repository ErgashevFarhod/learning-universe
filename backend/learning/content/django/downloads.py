"""Package only the authored files of a published teaching checkpoint."""
from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile

from .checkpoints import course
from .lessons import LESSONS
from .projects import CHECKPOINTS


FILES = CHECKPOINTS | course.snapshots
NUMBERS = {lesson["slug"]: lesson["number"] for lesson in LESSONS}
README = """# Django learning checkpoint

This is a standalone classroom example. Open this folder in VS Code.
Extract into a new folder. To continue an earlier copy, transfer the changed
files and apply migrations in that copy so its existing database is preserved.
Never overwrite your own .venv or db.sqlite3.

## macOS
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8001
```

## Windows PowerShell
```powershell
py -3 -m venv .venv
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe manage.py migrate
.\\.venv\\Scripts\\python.exe manage.py runserver 127.0.0.1:8001
```

Use the same interpreter for the commands in the lesson. Run extra commands
in another terminal opened in this folder. The lesson identifies the route
and the expected result. The development settings are for localhost only.
"""


def checkpoint_files(number):
    return {
        "README.md": README,
        "requirements.txt": "Django>=5.2,<5.3\n",
        **FILES[number],
    }


def checkpoint_archive(number):
    stream = BytesIO()
    with ZipFile(stream, "w", ZIP_DEFLATED) as archive:
        for name, code in checkpoint_files(number).items():
            archive.writestr(name, code)
    stream.seek(0)
    return stream
