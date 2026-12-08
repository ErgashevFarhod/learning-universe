# Первичный аудит источников — 2026-10-25

**48/48 доступны**, текст получен через Google Drive. Это инвентаризация, а не полный методический аудит каждого слайда. Текстовый кэш: `source-materials/audit/extracted.json` (локальный, gitignored); устойчивый реестр: `source-manifest.json`. Названия ниже взяты из текста; темы — обнаруженные заголовки и фрагменты. Код в изображениях, внешние вложенные Docs, визуальное качество и полнота практики пока не проверены. Не выводить отсутствие темы из отсутствия текста.

## Карта презентаций
| ID | Исходное название | Слайды | Обнаруженные темы | Предлагаемые занятия | Нужная визуализация |
|---|---|---:|---|---|---|
| [django-01](https://docs.google.com/presentation/d/1p6PCs2x_uyCdFwmHWHZIzf3nZbtbvxmnFHO9XxrzurQ/edit) | Python/Django / Урок - 1. Знакомство с Django | 22 | Framework, MTV, проект академии | 47–49 | Путь HTTP-запроса |
| [django-02](https://docs.google.com/presentation/d/1R2ioRAVnDJ46ti3iQlOnhGwgDX0H35FM7ZU4WMVvgwE/edit) | Python/Django / Урок - 2. | 23 | SQL, БД, маршрутизатор/view/template | 50–56 | Связь модели и таблицы |
| [django-03](https://docs.google.com/presentation/d/1JaYM2nFKUAjP4vdndceVFea8PF1oHlphbkpBKIcOJuU/edit) | Python/Django / Урок - 3. | 23 | Teacher, миграции, admin | 56–57 | Модель → миграция → таблица |
| [django-04](https://docs.google.com/presentation/d/1snekLh1IbVaYaAbHQ4WywEl4kWbGE09GNWX3qbVPP1Q/edit) | Python/Django / Урок - 4. | 14 | Маршрутизация, include, детальная страница | 49, 59, 72 | URL resolver |
| [django-05](https://docs.google.com/presentation/d/1DVizlh1USu3YneQStpEZUEcweWd3-ISoqvzttnCzLKA/edit) | Python/Django / Урок - 5. | 17 | Application, формы заявок | 63–65 | POST → validation → redirect |
| [django-06](https://docs.google.com/presentation/d/13e46S4Cs5ZczUZVj7OakeyoOL7GyH3w_EfXynn_AsSU/edit) | Python/Django / Урок - 6. | 13 | ForeignKey и сохранение формы | 61–65 | Один ко многим |
| [django-07](https://docs.google.com/presentation/d/1U1pmLh8svEVvnOdALEQYEL2jNJ6Umi8jX9dqbU4M8s4/edit) | Python/Django / Урок - 7. Django | 17 | Старт блога и миграции | 56, 68–70 | Изменение схемы |
| [django-08](https://docs.google.com/presentation/d/1bq2I2VY44pQ7c1T8uNsuQDa7Ey3HY5AjXFujzfDyBJo/edit) | Python/Django / Урок - 8. Django | 12 | ORM, shell, Person | 58–60 | Python → SQL → данные |
| [django-09](https://docs.google.com/presentation/d/1qpOaIyn3aGwRJJDh_TsRJT2bzrNzQ50EeMGVPn1vKIA/edit) | Python/Django / Урок - 9. Django | 11 | Вывод постов и static files | 53, 71 | QuerySet → template |
| [django-10](https://docs.google.com/presentation/d/1Gx8P1h1YlxB-MIXfow3kCVjDpGfaNy4yK-aVk4BLfmo/edit) | Python/Django / Урок - 10. Django | 21 | Layout, ImageField, detail | 52, 66, 72, 80 | Файлы и БД |
| [django-11](https://docs.google.com/presentation/d/1KqdjfHj9yifVLnhf8GfDWW2oTm4nimz2_RV_MPIDycg/edit) | Python/Django / Урок - 11. Django | 14 | Изменение и удаление | 74–75 | POST и проверка владельца |
| [django-12](https://docs.google.com/presentation/d/1VvXZe5H9I4JQ83XI24XrlKZr7KdB2ETYtV8Xia6oKa8/edit) | Python/Django / Урок - 12. Django | 9 | Регистрация и приложение users | 76 | Создание пользователя |
| [django-13](https://docs.google.com/presentation/d/1YzyDwiDRaZWsRmhQWoIpyT3YhhtQoleKXmmY0FCndfY/edit) | Python/Django / Урок - 13. Django | 15 | Вход/выход, AuthenticationForm | 77 | Сессия и cookie |
| [django-14](https://docs.google.com/presentation/d/1CPKdRW_9R7pcj6mep6Q3IsctcWpKeOhCzrEbHyVyrOI/edit) | Python/Django / Урок - 14. Django | 8 | Автор публикации и миграция | 56, 78 | Авторство и сохранение данных |
| [django-15](https://docs.google.com/presentation/d/1W6NqlsfG-4qShZ-v1ef0oAauODP4gPD3_LUkePgOCq8/edit) | Python/Django / Урок - 15. Django | 23 | Лайки, дизлайки, ManyToMany | 62, 86 | Связь многие-ко-многим |
| [django-16](https://docs.google.com/presentation/d/1WKl13BgjzwZSrMR3-sje26ZBIl3pHCm4UAI7pHUIde8/edit) | Python/Django / Урок - 16. Django | 12 | Модель комментария | 81–82 | Post → comments |
| [django-17](https://docs.google.com/presentation/d/1BMHavfXLSgOxIvoCFX6h00s0bRE-6m5BxF3GspdFPFc/edit) | Python/Django / Урок - 17. Django | 11 | Удаление комментария | 82 | Проверка прав до удаления |
| [django-18](https://docs.google.com/presentation/d/1idhXU7wTaQ7gMPF62h8FTYRNoz3taCBljEvGnmsnYWk/edit) | Python/Django / Урок - 18. Django | 22 | Показ комментариев и авторства | 78, 82 | Owner permission |
| [django-19](https://docs.google.com/presentation/d/1ymwY8bMKwX34xuZhhyzyKEauo4lg8EjM8QmO4-9gDo0/edit) | Python/Django / Урок - 19. Django | 22 | Третий проект: интернет-магазин | 68 | Сравнить предметные модели |
| [django-20](https://docs.google.com/presentation/d/1hJLO_A4HGxmO7Ing0RGsBrS-am-ev7yBuJdMF5x0Wkc/edit) | Python/Django / Урок - 20. Django | 23 | Модели и типы полей | 55 | Поле → тип БД |
| [django-21](https://docs.google.com/presentation/d/1sMjYDQySOoOoBAeO3HgJ6IZg4mfxWCp9P7ZtVHa6af0/edit) | Python/Django / Урок - 21. Django | 31 | Расширение ORM | 58–62, 85 | QuerySet и запрос |
| [django-22](https://docs.google.com/presentation/d/1meRk6KjnBnpG0tTk9NTxm5aNaeyBjiVyHB1dwuia1_w/edit) | Python/Django / Урок - 22. Django | 18 | Layout магазина, Bulma | 52–53, 69 | Шаблон и наследование |
| [django-23](https://docs.google.com/presentation/d/1ZaxGaegM3xoEDd3baVYIr6tWHYbkXDkSoRhNIBviBYU/edit) | Python/Django / Урок - 23. Django | 16 | Повтор регистрации users | 76 | Auth flow |
| [django-24](https://docs.google.com/presentation/d/1lsxaaLrAwwXD-ZYRNFTxkWDcJPAij2dNEdQ5YbZk5i4/edit) | Python/Django / Урок - 24. Django | 27 | Выход, проверка авторизации | 77–78 | Серверная авторизация |
| [django-25](https://docs.google.com/presentation/d/1qmvSo1V6yPqTCqRWXL1Pswu0KCS_iSHbS-UB_K3dEJk/edit) | Python/Django / Урок - 25. Django | 25 | Детальная страница продукта | 72 | Маршрут → объект |
| [django-26](https://docs.google.com/presentation/d/1l6UY3r2o3ntIWxfjS0RLeVNp94Gca2G74sNY8QpxrqY/edit) | Python/Django / Урок - 26. Django | 19 | Корзина и create_order | 86 | Набор связанных записей |
| [django-27](https://docs.google.com/presentation/d/1PLenzgE3ktsLOycmH-3Pvd-EH9K_NgzopJZyBFYBVcA/edit) | Python/Django / Урок - 27. Django | 14 | Редактирование профиля | 79 | User/Profile |
| [django-28](https://docs.google.com/presentation/d/1wf6gadhvI2jEztjq4m2C145R-z1dsKhr8ZjbNnmC2d4/edit) | Python/Django / Урок - 28. Django | 24 | Модель отзывов, RATE_CHOICES | 81–82 | Review → user/product |
| [html-01](https://docs.google.com/presentation/d/1ZvWPfDSWN7VeMuNmrVkcCI0pEjj_oucZYvNsK1Tz3t4/edit) | HTML / Урок 1. Введение в HTML | 21 | HTML, простой документ | 1–2 | DOM-дерево |
| [html-02](https://docs.google.com/presentation/d/1MGrtyJ1MsDXnx82jMjVnKFSWNYtdKjmaKpf91JmtJjQ/edit) | HTML / Урок 2. Введение в HTML | 22 | Теги и их виды | 1–2 | Вложенность |
| [html-03](https://docs.google.com/presentation/d/1ba6jZDvtkCVRuUMeShpM6RPhUWB__sWQOmZRV_dOxl0/edit) | HTML / Урок 3. Списки и ссылки | 10 | Списки и ссылки | 3–4 | Ссылки и структура |
| [html-04](https://docs.google.com/presentation/d/1SnDRp60tbkGqKoY__8XymLJFiTKF_WjppDGAGkQiYvA/edit) | HTML / Урок 4. Относительный путь | 11 | Абсолютные и относительные пути | 3 | Файловое дерево |
| [html-05](https://docs.google.com/presentation/d/1th3VO9UPMzJWGWYgqpWpva5ih1OwTeAad9Ovg_fjxAo/edit) | HTML / Урок 5. Таблицы | 19 | Таблицы, thead/tbody/tfoot, объединение ячеек | 5 | Сетка ячеек |
| [html-06](https://docs.google.com/presentation/d/1pzCenw21tr5gd-bOEEx9s6RfKxKWAfo7hLul_aBGsvI/edit) | HTML / Урок 6. Формы | 26 | Формы и типы input | 6–7 | Форма → запрос |
| [css-01](https://docs.google.com/presentation/d/1AeI1lB-kyGXrNA8wAdTnoP0rc2c0gPwjvE5ETCmYXjk/edit) | HTML / Урок 7. CSS | 13 | CSS: правило, селектор, подключение | 8 | Каскад |
| [css-02](https://docs.google.com/presentation/d/1rEKD9MmfLxcFjAPvItE2VHnagLH3pwLITyUZpjtRHt0/edit) | HTML / Урок 8. CSS | 18 | Шрифт и текст | 9 | Свойство → результат |
| [css-03](https://docs.google.com/presentation/d/1VjI3v7c7-YYsFDCX7ognFkQIM8ym9DC_gsJgYfmRAaM/edit) | HTML / Урок 9. CSS | 24 | Размеры, border, padding/margin | 10 | Box model |
| [css-04](https://docs.google.com/presentation/d/1h4b-pYqzjJ6nmwat9kFkxH2odTMHC7DKrDepVZbS3EY/edit) | Урок 10 - HTML / HTML | 13 | border-radius, box-shadow, keyframes | 9–10 | Краткий эффект без отдельного курса анимаций |
| [css-05](https://docs.google.com/presentation/d/18w9zXPvPidiz6qXXOFNXDNnxsh0lr5GPmEnxbFpn3OY/edit) | HTML / Урок 11. CSS | 10 | float, display, flex | 11–13 | Оси flex |
| [python-01](https://docs.google.com/presentation/d/1e6I6aZJoFsHtl-aj5SHpZgWJisiDUvAVisYbZ48cNUc/edit) | Python / Урок 1. Введение в Python | 15 | Введение, возможности, установка Python | 19 | Запуск программы |
| [python-02](https://docs.google.com/presentation/d/1QS0g5mt7MSA9RcOOCkH5GpolQQQHhh_XxXetlNr1QQE/edit) | Python / Урок 2. Переменные | 33 | Переменные, типы, арифметика | 20–21 | Имя → объект |
| [python-03](https://docs.google.com/presentation/d/1OOIgV2b40fpMOIcF6-AmElx0uyLfx6j5LVvNumvE5OY/edit) | Python / Урок 3. Операторы и их типы в Python | 20 | Сравнения, логика, условия | 22–23 | Ветвление |
| [python-04](https://docs.google.com/presentation/d/130mJds4WPcFQd3rIIAQEEIw2uPAfEjH6Be-MlbD40d4/edit) | Python / Урок 4. Циклы в Python | 25 | for, while, range | 24–27 | Итерации |
| [python-05](https://docs.google.com/presentation/d/1-0aJdiDsAnC-q9bz3dq-3DnQ_Tt0aojqdqMSc8IhedA/edit) | Python / Урок 5. Списки | 31 | Списки, индексы, методы | 30–31 | Индексы и мутации |
| [python-06](https://docs.google.com/presentation/d/1LOmTuWWawaBAgBdaDa8_u60spLtWgu18yHwcqnFKsxQ/edit) | Python / Урок 6. Функции в Python | 19 | Функции, аргументы, return | 35–37 | Стек вызовов |
| [python-07](https://docs.google.com/presentation/d/1FrvDULQ3ud_mihXkHXWy-6tw0DKs1Z5U533X18skLtA/edit) | Python / Урок 7. Кортежи и словари | 34 | Словари и кортежи | 32–34 | Индекс против ключа |
| [python-08](https://docs.google.com/presentation/d/1j6NfDRIn1rQdBkN8cDnyy5davNyAOL3oMaX52rWyOKk/edit) | Pythonic way / Разработчики языка Python придерживаются определённой философии программирования, называемой «The Zen of Python» («Дзен Питона», или «Дзен Пайтона»). Её текст выдаётся интерпретатором Python по команде import this (работает один раз за сессию). | 10 | Pythonic way | 36, 45 | Читаемость на примерах |
| [oop-01](https://docs.google.com/presentation/d/1aO0YORZwIiMf1cVEZLEBPTeRRRzXIG7C7T7gRE_h3Ac/edit) | ООП / Урок 9 - ООП | 18 | Модули, math, основы ООП | 38–45 | Класс → экземпляры |

## Проверенные находки и решения
- Django 1–6 строят сайт академии; 7 начинает блог; 19 объявляет третий проект — магазин. Объединяем учебные механизмы вокруг одного проекта публикаций; финальная детализация после полного аудита. Повторяющиеся ORM, layout и auth использовать для закрепления, а не запуска трёх независимых приложений.
- Django 14 в извлечённом тексте предлагает удалить БД при добавлении автора. В новом уроке объяснить data migration / временное nullable поле / backfill / constraint, сохраняя данные. Не переносить инструкцию как рекомендуемую практику.
- Python 6 содержит `count_square_area(a)` с `return a * 4`: имя говорит о площади, выражение — о периметре. При подготовке авторского урока развести эти задачи и проверить результаты тестами.
- Python 3 описывает разные приоритеты групп сравнений; это требует исправления по официальной спецификации. До публикации проверить все аналогичные таблицы.
- Python 7 объединяет словари и кортежи; переносим кортежи к спискам, множества к словарям в рамках утверждённых 18 занятий.
- CSS 4 уделяет место keyframes/теням; оставить небольшой пример и не вытеснять layout/адаптивность. CSS 5 содержит формулировку align-items про несколько строк; при переработке отделить align-items от align-content.
- ООП-презентация начинается с модулей и math. 18 слайдов не доказывают достаточности для ООП; нужны отдельные объяснения экземпляра, self, __init__, атрибутов, взаимодействия и наследования.

## Методический аудит: обязательная карточка каждой презентации
Следующий проход создаёт `docs/audits/<subject>-<number>.md`: источник/ID/дата, фактические темы по слайдам, краткое содержание, примеры и результаты запуска, условия задач, сильные стороны объяснений, сжатые места, prerequisites, дополнения, объединение повторов, визуализации, mapping на session IDs, статус RU/UZ. Каждое поле имеет evidence или «не проверено»; не генерировать одинаковую положительную оценку для 48 файлов.
Сначала HTML 1–6 и CSS 1–5 для первого блока; параллельность агентов не подразумевается. Затем Python 1–8/ООП с проверкой примеров. Затем Django 1–28, включая вложенные ссылки и устаревшие практики. Изображения смотреть адресно, текст повторно не извлекать без причины.

## Внешние ориентиры
- [Stepik «Поколение Python»](https://stepik.org/course/58852/promo): адрес открывается, читабельный текст не извлечён. Полная последовательность и устройство упражнений **не проверены**. Принципы маленьких шагов и немедленного закрепления взяты из мастер-ТЗ; не приписываем их личному исследованию страниц курса.
- [Evol CSS](https://evoll.netlify.app/2-css/dars/): доступен текст. Видны свойства, таблицы значений, HTML/CSS-пример и результат. Заимствуем структуру справочного элемента, не оформление и не тексты. Есть неточности описаний, поэтому не использовать как техническую истину.
- [Статья с North2](https://gb.ru/blog/10-sajtov-s-neobychnym-dizajnom/): доступна. Сайт North2 и его реальные анимации в этом проходе не исследованы. Главный визуальный источник реализации — четыре пользовательских изображения и точное описание в ТЗ.
- [Python Classes](https://docs.python.org/3/tutorial/classes.html): прочитаны вводные объяснения классов/экземпляров/атрибутов/методов и scopes; этот источник поддерживает порядок «области видимости до углублённого ООП». Не копируем текст.
- [Django security](https://docs.djangoproject.com/en/5.2/topics/security/): проверены встроенные средства CSRF, escaping и ограничения хранения HTML. Применены session+CSRF и запрет HTML-исполнения контента.
- [Vite guide](https://vite.dev/guide/): проверены требования к Node; установленная Node 20.20.2 соответствует указанному минимуму 20.19.
