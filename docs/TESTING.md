# Проверки
## Автоматические — выполнены 2026-10-25
- `npm run build --prefix frontend`: TypeScript strict + Vite production build, успешно.
- `npm test --prefix frontend`: 3 теста — циклическая навигация, полнота RU/UZ ключей и шесть миров, корректная изменяющаяся SVG-геометрия.
- `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py test learning`: 6 тестов — guest/pending/approved/revoked, скрытие draft, невозможность повысить роль при регистрации, отсутствие/наличие CSRF token, malformed JSON/rate limit, отсутствие доступа студента в admin.
- Django system check: no issues. `makemigrations --check --dry-run`: no changes.
- Локальные миграции SQLite выполнены; seed_subjects создал только шесть предметов.
- npm audit после обновления Vitest до 4.1.12: 0 vulnerabilities (99 packages).
- HTTP /frontend: 200. /api/health/: `{"status":"ok"}`.

## Browser QA — выполнено
Chrome: HTML, CSS, Bulma, Python, ООП, Django доступны через навигацию. Проверены RU→UZ без смены текущего мира, мобильная ширина 390×844, три точки входа, окно закрытого доступа, закрытие и возврат фокуса. Визуально проверены desktop HTML и mobile Python. Дополнительно проверены пауза и обратный переход Django → ООП при остановленной анимации. Keyboard-only и сохранение языка после reload ещё не проверены. Итоговый screenshot: references/prototype-python.png.

## Не проверено / до выпуска
- PostgreSQL: Docker отсутствует, сервер PostgreSQL не запускался. SQLite не доказывает корректность блокировок и конкурентного rate limiting PostgreSQL.
- Полный end-to-end цикл UI регистрация → ручное одобрение → приватный урок: API проверен тестами, полноценный урок ещё не реализован.
- Проектор, слабый ноутбук, реальный iOS Safari, reduced-motion системная настройка, screen reader и формальная WCAG-проверка.
- Production HTTPS, proxy, recovery/MFA, приватные медиа, backups и нагрузочное тестирование.
- Достоверность и двуязычная методическая проверка каждого учебного примера; полный аудит исходных слайдов.

## Приёмочные сценарии следующего этапа
1. Новая регистрация не получает контент. Approved получает все предметы. Rejected/Revoked немедленно теряет доступ даже с прежней cookie.
2. Неполные RU/UZ нельзя публиковать; XSS payload показывается текстом; неизвестный visualization ID отклоняется.
3. Переключение языка сохраняет slug урока и текущую вкладку. Нет русских fallback в узбекском опубликованном уроке.
4. Визуализация даёт правильные промежуточные состояния, reset/previous/next; работает без анимации.
5. Django пример запускается с нуля по указанным файлам, тесты подтверждают ожидаемый результат.

## Итерация 2 — учебный модуль (2026-10-25)
- Backend: **15 тестов успешно**. Добавлены detail RU/UZ, порядок блоков, отсутствие correct_answer в JSON, no-store, pending/rejected/revoked/guest, CSRF answer endpoint, корректный/неверный/некорректный ответ, draft, неполный перевод, неизвестный блок/config, idempotent seed, реальный запуск двух авторских Python-примеров, staff-only draft preview.
- Frontend: **12 тестов успешно**. Включают базовые тесты первой итерации, граничные индексы/пустой список, matching RU/UZ keys, jsdom interactions: отрицательная индексация → результат, IndexError, reset; сохранение вкладки при смене языка; keyboard tabs; постепенное раскрытие; API practice feedback; отказ доступа.
- TypeScript strict + production build успешно; Django check и migration consistency успешно; миграция 0002 применена на SQLite. `bash -n scripts/dev.sh` успешно.
- После добавления testing-library/jsdom npm сообщил 0 vulnerabilities (150 packages).
- Локальные HTTP проверки подтвердили frontend 200 и API status ok после сообщения пользователя ERR_CONNECTION_REFUSED.
- Новая страница НЕ проверена визуально в браузере: доступ инструмента к служебной `data:` странице ошибки отклонён browser security policy. Ограничение не обходилось. jsdom не проверяет layout, размеры, настоящий clipboard, браузерную историю и экранный диктор.
- Материал остаётся draft; опубликованные реальные уроки не создавались. PostgreSQL и носительская проверка UZ не выполнены.


## ООП — 2026-10-29

44 backend tests (`DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py test learning`), 47 frontend tests (`npm test --prefix frontend`), production build (`npm run build --prefix frontend`) — успешно. Добавлены `learning/test_oop_lessons.py` и `OopExplorer.test.tsx`: реальные авторские Python-примеры и вывод, правила цены/количества, снимок заказа/независимые списки, RU/UZ API, ошибки схем и доступ, сохранение редакторских правок, показ вывода и состояния объектов в существующем LessonView. Django check / migration check — успешно, миграции не нужны.

Headless Chrome: 80 комбинаций урок/вкладка/язык/ширина, next/reset, числовая проверка и преподавательский режим; нулевое переполнение на 320px, ошибок страницы нет. Полный JSON: verification/oop-lessons.json. Визуально просмотрены desktop и mobile UZ screenshots. SQLite, без PostgreSQL и реального школьного/проекторного прогона; носительская приёмка UZ pending. Ученический Python не исполняется, самостоятельные файлы не оцениваются автоматически.


## Переработанный вводный ООП — 2026-10-29
47 backend /50 frontend tests passed; production build, Django check и migration check успешны.37 авторских/документных исполняемых фрагментов курса проверены на фактический stdout либо ожидаемый тип исключения,2 решения PDF-задач запущены отдельно. Новый test_oop_intro проверяет покрытие страниц6–15, пять вопросов, отсутствие video, связанные приватные задачи и неизменность42–45. PythonWorkspace tests проверяют сообщения/вывод Worker, stop/unmount cleanup и self/table.
Chrome: настоящий локальный Pyodide исполняет Book/Phone, показывает SyntaxError, останавливается Stop и по timeout. RU/UZ mobile320px и desktop1280px без page overflow. Новые принципы переключают собственные схемы. Протокол verification/oop-intro-revision.json. Документ и код находятся в репозитории; браузерная Python-среда не является серверным исполнителем или автоматической проверкой задания.
