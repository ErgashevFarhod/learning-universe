# Архитектура: первая итерация
## Границы
Monorepo: frontend/ React + TypeScript strict + Vite; backend/ Django 5.2; PostgreSQL 17 в compose.yaml. Локальный SQLite допускается только явным LU_SQLITE=1 для smoke-тестов, не заменяет PostgreSQL в стеке. Docker на текущем компьютере не обнаружен.
Один origin в production; Vite proxy /api, /admin, /static в разработке. Никаких токенов в localStorage. Django session cookie HttpOnly, SameSite=Lax, CSRF token для POST. TLS и secure cookies обязательны вне DEBUG. Auth throttle хранится в БД (20 запросов за 10 минут на IP и операцию). За reverse proxy потребуется доверенная нормализация клиентского IP; не читать произвольный X-Forwarded-For.

## Данные
User — стандартная Django auth-модель; AccessRequest — one-to-one, pending/approved/rejected/revoked, reviewer и timestamp. Staff не означает автоматический доступ к учебному API; superuser либо approved. Teacher — staff с минимальными Django permissions (настроить при вводе реальных преподавателей).
Course → CurriculumUnit → Content. Subject связывает шесть визуальных миров с контентом. Content хранит общую идентичность lesson/reference/exercise: slug, subject, unit, position, published, related. ContentTranslation хранит title, summary, prerequisites, objectives; unique(content, language).
LessonBlock хранит стабильный key, kind, position, code, visualization ID; BlockTranslation — локализованный текст. Код один на оба языка. Это позволяет редактировать материалы без новой React-страницы. Сейчас блоки сохраняются в admin; renderer и detail API запланированы.
Не создаём универсальную таблицу Translation для всех сущностей: FK и ограничения понятнее. Subject/Course/Unit имеют пару коротких локализованных названий; длинный учебный контент — отдельные переводы.
Следующие модели: ExerciseHint, Attempt, LearningProgress, ProjectMilestone, MediaAsset и revision snapshots. Они не реализованы и не имитируются JSON-заглушками. MediaAsset должен выдаваться приватным endpoint после проверки доступа, а не публичным MEDIA_URL.

## API v0 (реализовано)
GET /api/health/ — состояние процесса, не readiness БД.
GET /api/session/ — username, status, csrfToken.
POST /api/register/ — username/email/password; всегда pending, дополнительные role/status игнорируются.
POST /api/login/, POST /api/logout/ — сессии, CSRF.
GET /api/content/?subject=python&kind=lesson&lang=ru — только approved; только опубликованные заголовки. Проверка текущего доступа на каждый запрос, поэтому отзыв действует без ожидания истечения cookie.
Ошибки имеют стабильный error code; UI переводит сообщения. Список не содержит закрытых данных в frontend bundle.

## План API и движка
GET /api/content/<slug>/?lang=ru с тем же permission gate и serializer блоков. Stable slug сохраняет текущую страницу при смене языка. Отдельный allowlist renderer для visualization ID; запрет eval и произвольных React/JS из БД. Plain text рендерится через React escaping; Markdown при добавлении требует sanitization. Примеры HTML запускать только в sandboxed iframe без same-origin/scripts по умолчанию. Server-side выполнение ученического кода в этом этапе отсутствует.
Presentation mode — отображение тех же blocks, с увеличенным масштабом и пошаговым раскрытием, не дубль контента.

## Content Studio
/admin: предметы → курс/разделы → Content → RU/UZ и ordered blocks; редактирование текста блока через change link. По умолчанию draft; публикация отдельным action проверяет наличие обеих языковых версий и хотя бы одного блока. Django admin log сохраняет административные действия; полноценная история с diff/rollback и preview ещё не реализованы.
Оператор: создать материал, задать slug/subject/kind, добавить переводы, сохранить блоки, открыть каждый блок и заполнить RU/UZ, затем Publish. Для регистрации открыть AccessRequest, изменить статус; reviewer/time записываются автоматически.

## Не закрытые риски
Production security review, PostgreSQL integration/concurrency, HTTPS deployment, приватные медиа, backup/restore, MFA администратора, account recovery, более точные rate limits и формы редактора — до запуска. Код не объявляется готовым к production.


## Реализовано в итерации 2 (уточняет разделы плана выше)
GET /api/content/<slug>/?lang=ru — detail, published + RU/UZ completeness + allowlisted block validation; returns code/text/config without correct_answer. Cache-Control no-store.
POST /api/content/<slug>/answer/<key>/ — CSRF-protected, current approval, published material, integer answer and stable block key; returns correct and hint. No code evaluation and no attempts persistence.
GET detail с preview=1 и POST answer с preview="1" позволяют черновик только staff с learning.change_content. Superuser проходит штатные permission-проверки. Проверка полноты RU/UZ сохраняется и для preview.
Content.is_example маркирует учебный пример. LessonBlock.config содержит items для list-index, correct_answer — серверное целое число; BlockTranslation.hint — локализованная подсказка. Миграция 0002.
Маршрут frontend: /#/python/lessons/python-list-index; preview: /?preview=1#/python/lessons/python-list-index. Публикуемый контент не встроен в JS. Урок не требует отдельной React-страницы; тексты редактируются в admin. Модель индексации и интерфейсные подписи остаются кодом компонентов.

## Google OAuth
POST /api/auth/google/start/ requires CSRF, returns authorization URL. GET /api/auth/google/callback/ consumes session state, exchanges code with PKCE, verifies ID token with google-auth and nonce. GoogleIdentity maps sub to User. Current AccessRequest is checked on every private API. See GOOGLE_LOGIN.md for configuration.

## Current access policy (2026-10-26, supersedes registration/Google sections)
POST register returns 403 invitation_required. Google routes unmounted. AccessLink stores token hash, kind, issuer, target, expiry, usage and revocation; reset bound to current password hash. POST access-links/inspect and redeem require CSRF and rate limits. Invite issues approved student account; reset sets password only and logs out, invalidates all old sessions. Admin add permissions required to issue links; cannot reset staff/superusers. See INVITATIONS.md.

Local Vite POSTs: DEBUG trusts only http://127.0.0.1:5173 and http://localhost:5173 for CSRF Origin checks. Production explicit DJANGO_CSRF_TRUSTED_ORIGINS comma-separated origins; no wildcard. Token protection remains enabled.
