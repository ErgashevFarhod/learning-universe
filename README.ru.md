# Learning Universe

React + TypeScript + Vite, Django и PostgreSQL. Для локальной проверки уже используется SQLite: `backend/local.sqlite3`. В этой базе сохранены локальные аккаунты и опубликованные материалы. Не удаляйте её и не создавайте другую базу, если хотите продолжить с текущими данными.

В приложении есть 16 занятий HTML/CSS (196 экранов, RU/UZ), справочники HTML/CSS, 16 практических задач, 23 полноценных занятия Python до ООП и 5 занятий ООП №41–45 (RU/UZ). Это не означает завершение всей платформы на 96 занятий. Актуальный статус: [docs/PROGRESS.md](docs/PROGRESS.md).

## Где находятся файлы

Корневая папка на этом Mac:

```text
/Users/farhodergasev/main/ChatGPT/Learning Universe
```

- `frontend/src/` — интерфейс React, оформление и интерактивные компоненты.
- `frontend/package.json`, `frontend/package-lock.json`, `frontend/vite.config.ts` — зависимости и запуск frontend.
- `backend/config/` — настройки Django и маршруты API.
- `backend/learning/` — модели, доступ, API, административная панель, миграции и тесты.
- `backend/learning/content/` — учебные материалы; `web_course.py` — реестр 16 занятий HTML/CSS.
- `backend/requirements.txt` — зависимости Python.
- `docs/` — требования, принятые решения, источники и результаты проверок.
- `scripts/dev.sh` — совместный локальный запуск двух серверов.

Исходники находятся в обычных файлах проекта. `node_modules/`, `.venv/` и `dist/` — установленные зависимости и результат сборки, а не единственное место хранения кода. Локальная база, `.env` и исходные извлечённые материалы исключены из Git; резервную копию базы нужно хранить отдельно. Сохранение файлов само по себе не создаёт коммит Git.

## Обычный самостоятельный запуск на этом Mac

Зависимости уже установлены. Откройте два окна или две вкладки приложения «Терминал».

**1. Backend — первое окно, корень проекта:**

```sh
cd "/Users/farhodergasev/main/ChatGPT/Learning Universe"
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
```

**2. Frontend — второе окно, папка frontend:**

```sh
cd "/Users/farhodergasev/main/ChatGPT/Learning Universe/frontend"
npm run dev -- --port 5173 --strictPort
```

**3. Откройте сайт:** [http://127.0.0.1:5173/](http://127.0.0.1:5173/).

Административная панель через тот же адрес: [http://127.0.0.1:5173/admin/](http://127.0.0.1:5173/admin/). Входите существующим аккаунтом; запуск серверов не требует создания нового аккаунта или ключа Google.

Оба терминала должны оставаться открытыми. `Control+C` останавливает соответствующий сервер. После выключения компьютера или остановки процессов повторите команды. Это локальный режим: сайт доступен на этом компьютере, публикация в интернете настраивается отдельно.

### Запуск одной командой

Из корня проекта можно запустить существующий помощник:

```sh
cd "/Users/farhodergasev/main/ChatGPT/Learning Universe"
bash scripts/dev.sh --sqlite
```

Он применяет миграции, проверяет наличие демонстрационного Python-модуля (существующий не перезаписывает) и запускает оба сервера. `Control+C` останавливает оба. Если существует `.env`, помощник загружает его: не задавайте там `LU_SQLITE=0` для этого локального режима. Прямой запуск в двух терминалах выше явно выбирает текущую SQLite-базу и не запускает команды наполнения.

## Зависимости и первая установка на macOS

Нужны Node.js **20.19+ в ветке 20 либо 22.12+ в более новой поддерживаемой ветке**, npm и Python **3.12+**. В текущем окружении проверены Node 20.20.2, npm 10.8.2 и Python 3.12.12. Установите Node/Python заранее; команды ниже не устанавливают системные программы. Для локальной SQLite Docker не нужен.

Только при первой установке или восстановлении зависимостей, из корня:

```sh
cd "/Users/farhodergasev/main/ChatGPT/Learning Universe"
python3.12 -m venv backend/.venv
backend/.venv/bin/python -m pip install -r backend/requirements.txt
npm ci --prefix frontend
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py migrate
```

Не пересоздавайте исправное окружение при каждом запуске. После обновления проекта применяйте новые миграции той же командой `migrate` перед запуском Django.

**Только для новой пустой локальной базы**, если нужны исходные материалы и собственный администратор:

```sh
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_html_reference --publish
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_web_lessons --publish
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_web_resources --publish
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_oop_lessons --publish
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py update_oop_intro
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py update_oop_reference
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py createsuperuser
```

Команды наполнения сохраняют существующие записи; они не нужны для обычного запуска текущей базы. Пароль администратора вводится в терминале и не хранится в README.

Регистрация закрытая: преподаватель выдаёт ссылку-приглашение, ученик выбирает никнейм и свой пароль. Сброс пароля — через одноразовую ссылку преподавателя. Google-вход отключён, OAuth-ключи для запуска не нужны. Подробнее: [docs/INVITATIONS.md](docs/INVITATIONS.md).

## Как связаны frontend и backend

Vite слушает `127.0.0.1:5173`. Запросы `/api`, `/admin` и `/static` перенаправляются на Django `127.0.0.1:8000` согласно `frontend/vite.config.ts`. Поэтому для входа и материалов нужны оба процесса. Используйте в браузере один адрес `127.0.0.1:5173`, включая админку.

`DJANGO_DEBUG=1` включает локальные настройки Django; `LU_SQLITE=1` выбирает существующий файл SQLite. Без этого флага Django ожидает PostgreSQL. Django самостоятельно не загружает `.env`: это делает помощник запуска или команда `source` в терминале.

## PostgreSQL — отдельный вариант запуска

Основная проектная БД — PostgreSQL. Этот вариант требует установленного и запущенного Docker Desktop с Docker Compose. Он использует другую базу: существующие аккаунты и материалы из SQLite автоматически туда не переносятся. Локальная интеграция PostgreSQL пока не проверена.

В корне проекта **один раз**, если `.env` ещё не существует:

```sh
cp .env.example .env
```

В локальном `.env` замените `DJANGO_SECRET_KEY` и `POSTGRES_PASSWORD` своими случайными значениями. Оставьте `DJANGO_DEBUG=1` для локальной разработки. Не публикуйте `.env`.

В первом терминале из корня:

```sh
set -a
source .env
set +a
export DJANGO_DEBUG=1 LU_SQLITE=0
docker compose up -d db
docker compose ps
```

Дождитесь состояния `healthy` у `db`, затем в том же терминале:

```sh
backend/.venv/bin/python backend/manage.py migrate
backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
```

Frontend запускается во втором терминале точно как в основном разделе. Для пустой PostgreSQL-базы команды наполнения и `createsuperuser` выполняются без `LU_SQLITE=1`, в окружении этого первого терминала. Совместный помощник для PostgreSQL: `bash scripts/dev.sh` после загрузки `.env` и запуска БД.

## Если сайт не открывается

`ERR_CONNECTION_REFUSED` на порту 5173 означает отсутствие доступного frontend-сервера. При проверке 2026-10-26 оба порта, 5173 и 8000, были свободны: процессы не работали. Точная причина их предшествующего завершения не установлена. После повторного запуска frontend и API ответили успешно; ошибка приложения при запуске не воспроизвелась.

Проверка из отдельного терминала:

```sh
lsof -nP -iTCP:5173 -sTCP:LISTEN
lsof -nP -iTCP:8000 -sTCP:LISTEN
curl http://127.0.0.1:5173/api/health/
```

Ожидаемый ответ последней команды: `{"status": "ok"}`. Если главная открывается, но вход не работает, проверьте терминал Django и порт 8000. Если порт занят, найдите уже запущенный сервер и используйте его либо остановите его через `Control+C` в его терминале. Не запускайте второй экземпляр поверх него. `--strictPort` предотвращает незаметный переход Vite на другой порт.

## Проверки проекта

Из корня, на локальной SQLite:

```sh
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py check
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py test learning
npm test --prefix frontend
npm run build --prefix frontend
```

Тесты Django используют отдельную тестовую базу. Сборка frontend создаёт `frontend/dist/` и не запускает сервер Django.

## Продолжение разработки

Начать с [AGENTS.md](AGENTS.md), [docs/PROGRESS.md](docs/PROGRESS.md) и [docs/DECISIONS.md](docs/DECISIONS.md). Архитектура: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Для HTML/CSS: [docs/HTML_CSS_PLAN.md](docs/HTML_CSS_PLAN.md). Не генерировать уже существующие занятия повторно.


Python в задачах ООП выполняется локально в браузере (Pyodide). `npm install`, `npm run dev` и `npm run build` автоматически подготавливают runtime из установленного npm-пакета; CDN для запуска не используется. Первое выполнение загружает около 12 МБ с вашего же сервера. Выполнение ограничено 5 секундами после загрузки; есть Stop. Для `input()` заранее заполните раскрываемый блок входных данных, результаты не являются автоматической оценкой. Текущий первый урок: [docs/OOP_LESSONS.md](docs/OOP_LESSONS.md).

Задачи ООП собраны по урокам: пять страниц для уроков41–45:3,4,3,3и3задания соответственно. Для обновления только этой страницы без повторного наполнения теории: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py group_oop_tasks`.

Второй урок ООП (№42, главы4–5 PDF) и его задачи обновляются отдельно: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py update_oop_methods`. Команда сохраняет одноразовый локальный бэкап старой версии42 и не меняет41/43–45.

Оставшиеся уроки ООП43–45 и их задачи: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py update_oop_remaining` (либо `--lesson 43`,44или45). Первые два урока сохраняются. Текущий магазин — консольный учебный пример из simple_shop.py; это ещё не сайт Django.

Справочник ООП: `http://127.0.0.1:5173/#/oop/reference` (после входа). В существующей базе его устанавливает только `update_oop_reference`; команда не переписывает уроки/задачи. Состав: [docs/OOP_REFERENCE.md](docs/OOP_REFERENCE.md).

## Python: новые занятия

Первый полноценный урок: [Python01](http://127.0.0.1:5173/#/python/lessons/python-01-first-program), после входа. Из корня: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_python_lessons --lesson 1 --publish`. Устанавливаются только отсутствующие готовые уроки, правки существующих сохраняются. На новой БД сначала `seed_subjects`. Реестр, состояние и следующий шаг: [docs/PYTHON_LESSONS.md](docs/PYTHON_LESSONS.md).

Первый Python-урок расширен знакомством с backend, языком, четырьмя типами и интерактивными схемами. Для существующей БД из корня: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py expand_python_intro`. Эта команда сохраняет имеющиеся тексты/код/переводы и добавляет недостающие разделы. Обычный seed сохраняет уже установленный урок; на новой БД ставит расширенный вариант сразу.

Актуальный статус Python: **23 из 23** занятий до ООП написаны, установлены и технически проверены. Всё RU/UZ, конспект/режим преподавателя, код с разбором и закрытые пары упражнений. Последние темы: словари, множества, args/kwargs, import, исключения, файлы/with/JSON. Для модулей и данных есть редактируемые вспомогательные виртуальные файлы. Каждый Run начинает новый browser worker; записанные им файлы не становятся постоянными файлами Mac. Последний урок даёт отдельные save_profile.py/read_profile.py для настоящей проверки на диске. Классная и носительская UZ-приёмка ещё впереди. Реестр: `backend/learning/content/python_course.py`; итог и ограничения: [docs/PYTHON_CONTINUATION.md](docs/PYTHON_CONTINUATION.md).

## Python: задачи и решения преподавателя

Для всех 23 занятий есть по 7 задач (161, RU/UZ), в разделе [Python → Задачи](http://127.0.0.1:5173/#/python/tasks). На существующей базе из корня проекта:

```sh
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py migrate
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_python_tasks
```

На новой базе сначала установите предметы и Python-уроки командами выше. Повторный seed сохраняет ручные правки. В локальной учётной записи `farhod_review` доступен закрытый блок «Решение» под каждой задачей. Ученикам решения не отправляются; право контролируется Django. Run запускает Python, но не выставляет оценку. Подробности: [docs/PYTHON_TASKS.md](docs/PYTHON_TASKS.md).

Справочник Python: [открыть](http://127.0.0.1:5173/#/python/reference), 229 примеров RU/UZ. Установка/обновление из корня: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py update_python_reference`. Подробнее: [docs/PYTHON_REFERENCE.md](docs/PYTHON_REFERENCE.md).

## Django: уроки, задачи и справочник

В локальной базе используются те же команды, что и для остальных материалов. Из корня репозитория:

```bash
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_django_lessons --publish
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_django_tasks
DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_django_reference
```

Установка сохраняет существующие записи. Учебный ZIP запускается отдельно на порту 8001, а сайт Learning Universe использует свои порты 5173 и 8000. Порядок занятий и источники описаны в [Django 01–47](docs/DJANGO_COURSE.md). Команды для отдельного проекта доступны в [примерах Django](examples/django-course/README.md).
