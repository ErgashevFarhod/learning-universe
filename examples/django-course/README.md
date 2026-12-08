# Learning Blog — три контрольные версии

`01-first-start` — новый проект: стартовая страница Django на `/`.
`02-first-view` — приложение blog, первая view на `/blog/`.
`03-routing` — `/blog/`, `/blog/about/`, `/blog/1/`, namespace/reverse и404.

Это отдельные версии одного учебного проекта для сравнения. На занятии ученики постепенно пишут свою папку `learning_blog`, а не запускают три сервера одновременно. Файлы приложения Learning Universe не заменяйте этими файлами.

## macOS

В терминале перейдите в одну из папок, например `03-routing`, и выполните:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install "Django>=5.2,<5.3"
.venv/bin/python manage.py check
.venv/bin/python manage.py runserver 127.0.0.1:8001
```

## Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "Django>=5.2,<5.3"
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

Используем Python3.12. Активация окружения не требуется, пути к Python явные. Не создавайте окружение повторно, если оно уже готово. Сервер занимает терминал; Ctrl+C останавливает только этот запущенный процесс. Если порт занят вашим уже работающим учебным сервером, сначала откройте его страницу.

Для02/03 откройте `http://127.0.0.1:8001/blog/`. В03 `.../blog/1/` отвечает200, `.../blog/999/` и `.../blog/hello/` отвечают404 по разным причинам. Оба случая ожидаемы. В версиях02/03 корень `/` не настроен и отвечает404.

Неиспользуемые файлы models.py/admin.py пока пустые: собственных моделей и их данных ещё нет. Предупреждение о неприменённых миграциях стандартных приложений не мешает этим публичным учебным страницам. Настоящие модели/миграции вводятся позже. Стандартный SQLite-конфиг здесь — локальная заготовка Django; стек и база платформы не менялись. Эти локальные примеры не подготовлены для публичного деплоя.

Источник контрольных версий: `backend/learning/content/django/projects.py`. Тесты собирают такие же проекты во временной папке, запускают настоящий Django check и Client, проверяют статусы/передачу параметра/namespace/reverse. Текст и код браузерных лабораторий не выдают симуляцию за настоящий сервер.

## Checkpoints 04–47

Open the lesson in Learning Universe and use its project ZIP, or create the
same files locally from the repository root:

```sh
python3 scripts/django_checkpoint.py 47 ~/Desktop/reading-room
```

Choose a new or empty destination. Follow the extracted README for macOS or
Windows. Use `/blog/` from lesson 02 and `/press/` from lesson 23 on port 8001.
To continue the same database, copy the changes into your classroom project
and run its migrations. The archive contains no database or teacher solutions.
