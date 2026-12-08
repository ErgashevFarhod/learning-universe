"""Original transfer exercises. Solutions are installed only in the teacher table."""
import re
from pathlib import Path

from .lessons import LESSONS


def tasks():
    raw = Path(__file__).with_name("tasks.txt").read_text(encoding="utf-8")
    records = re.split(r"^@@ (?=\d{2} ¦ )", raw, flags=re.MULTILINE)
    for record in records[1:]:
        header, ru, uz, rest = record.split("\n", maxsplit=3)
        number, title, uz_title = header.split(" ¦ ")
        chunks = re.split(r"^@@ ", rest, flags=re.MULTILINE)
        files = []
        for chunk in chunks[1:]:
            name, code = chunk.split("\n", maxsplit=1)
            files.append({"name": name, "code": code.rstrip() + "\n"})
        yield {
            "number": int(number),
            "lesson": LESSONS[int(number) - 1],
            "ru": f"{title}\n\n{ru.removeprefix('RU¦')}",
            "uz": f"{uz_title}\n\n{uz.removeprefix('UZ¦')}",
            "files": files,
        }
