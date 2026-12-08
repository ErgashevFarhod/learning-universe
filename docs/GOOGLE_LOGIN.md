# Вход через Google

Реализация готова к подключению; реальный вход не активен без OAuth-клиента владельца. Кнопка показывает это честно. Новая Google-учётная запись получает pending; преподаватель одобряет AccessRequest в admin. Регистрация по логину/паролю остаётся доступна.

## Настройка владельцем
1. Откройте https://console.cloud.google.com/ и создайте проект Learning Universe.
2. В Google Auth Platform заполните Branding: название приложения, контактный email. Выберите Audience External (если доступ нужен обычным Google-аккаунтам). В режиме Testing добавьте свой email в Test users.
3. В Clients создайте OAuth client типа Web application.
4. Добавьте Authorized redirect URI **точно**: `http://127.0.0.1:5173/api/auth/google/callback/`.
5. Скопируйте `.env.example` в `.env`, если файла ещё нет. Если он уже есть, добавьте только Google-переменные, не заменяя остальное. Впишите GOOGLE_CLIENT_ID и GOOGLE_CLIENT_SECRET. Не отправляйте secret в чат и не коммитьте `.env`.
6. Оставьте GOOGLE_REDIRECT_URI как выше, FRONTEND_ORIGIN=`http://127.0.0.1:5173`. Запустите обе части через `bash scripts/dev.sh --sqlite`; ранее запущенные экземпляры остановите в их терминалах. Скрипт читает `.env`.
7. Откройте сайт именно на 127.0.0.1:5173 → Войти → Войти через Google. Откроется Google с выбором аккаунта; первый раз может потребоваться согласие на email/профиль.
8. После возвращения заявка будет pending. В существующей административной учётной записи одобрите её. Google-вход сам по себе не открывает курс.

Для production потребуются собственный HTTPS-домен, соответствующие origin/redirect URI, настройка consent screen и проверка требований Google. Публичная публикация этим изменением не выполняется.

## Что проверяет сервер
Authorization code flow; CSRF-protected POST start; state привязан к Django session и одноразовый, срок 10 минут; PKCE S256; nonce; официальная google-auth проверяет подпись, issuer, audience, expiry ID token. Обязателен verified email. Identity связана по Google sub, не по email. Автоматического объединения с существующим паролем/администратором нет. Неактивный пользователь не входит, rejected/revoked не повышаются. Токены не сохраняются, secret не отправляется frontend.

## Локальная проверка владельцем
Создана `farhod_review`: approved, staff с ограниченными правами просмотра контента и change_content для draft preview. Не superuser; не управляет пользователями и одобрением заявок. Пароль выдан только в текущем чате, в репозиторий не записан.
После входа: `http://127.0.0.1:5173/?preview=1#/python/lessons/python-list-index`.
Другие разделы могут быть пустыми: курс ещё не наполнен. Черновик не опубликован.

Источник протокола: https://developers.google.com/identity/openid-connect/openid-connect

## Current cloud setup (2026-10-25)
Project already created: Learning Universe / acquired-script-512715-e6 / 531161660313. Do not create another project. MFA requirement resolved. OAuth client not yet created because Google Auth console overview/branding remain stuck on loading. No billing enabled.
