# HTML/CSS: implementation and teaching plan

2026-11-10. Reviewed all 16 presentations and revised seven existing screens. HTML 01 now asks learners to read the example before creating a file. HTML 03 shows a visible jump to an anchor. HTML 04 includes the project tree. HTML 05 shows where to put the CSS for table borders. CSS 01 includes both files for the first stylesheet. CSS 02 gives a short Inspect → Styles check. CSS 07 compares wrapping and shrinking under the same width. The course still has 196 screens. Existing installations can sync these screens with `update_web_teaching_examples`.

2026-11-09. HTML 01 now has 13 screens. Screen 03 introduces DOCTYPE and walks through creating and saving index.html and accepting the Emmet suggestion in VS Code. Two subsequent screens explain the meta settings and launch the saved file in Live Server. The optional Material Icon Theme walkthrough sits below the launch steps. The original screenshots came from the owner. The labeled Explorer and Live Server panels are diagrams. There are now 196 screens across the same 16 lessons. Use `update_html_first_lesson` for an existing installation and the standard seed command for a fresh one.

2026-11-04: owner-approved public orientation **HTML0** is a separate29-screen RU/UZ introduction outside these16sessions. It is installed; do not regenerate. Scope, original sources, access exception and120-minute teaching plan: [HTML_ZERO.md](HTML_ZERO.md). Other lessons remain private.

Owner request is preserved in tasks/HTML_CSS_BRIEF.md (2026-10-26). Scope: lessons and reference only, within existing React/Django architecture. Tasks and other subjects are excluded. New HTML/CSS lessons use sequential interactive presentations and notes from the same blocks; this supersedes the four-tab lesson format for these two subjects only.

## Переразбивка HTML по итогам занятий — 2026-11-11

Шесть уроков по 120 минут. Открытое знакомство HTML 0 идёт отдельно. Десять занятий CSS идут после них.

| № | Что ученик делает в классе | Практика |
| --- | --- | --- |
| 1 | Создаёт HTML-файл в VS Code, разбирает каркас, уровни h1–h6 и первую ссылку. | Афиша, карта курса, дневник, страница с двумя якорями, приглашение. |
| 2 | Объединяет прежние темы текста, контейнеров, списков и ссылок в одной странице. Сравнивает цветные блок и часть строки. | Карта парка, план поездки, карточки с div/span, путеводитель с тремя уровнями, программа фестиваля. |
| 3 | Читает дерево файлов, строит относительные пути и добавляет изображения с alt. | Три варианта изображений и два перехода между файлами. |
| 4 | Собирает таблицу и проверяет заголовки, секции и объединение ячеек. | Меню, расписание, итог заказа, общая шапка, объединение строк. |
| 5 | Собирает форму, связывает label с input, выбирает type и проверяет ограничения ввода. | Гостевой пропуск, подписка, билеты, экран входа и запись в кружок. |
| 6 | Строит группы выбора, select и textarea. Прослеживает name/value, GET/POST и выбор файла. | Радиокнопки, флажки, мастерская, отзыв и поисковая форма. |

Первые три упражнения подходят для проверки базового навыка. Четвёртое и пятое можно оставить на самостоятельную работу или завершить в классе. Доступны «Теория» и «Практика», а внутри теории сохраняются презентация и конспект. Все упражнения содержат условие RU/UZ, один HTML-редактор, образец, предпросмотр собственной работы и критерии самопроверки. Цвет карточек и границы таблиц заданы одинаково в обоих окнах. Рабочие переходы между отдельными файлами и отправку форм проверяют локально.

Для новой базы используются `seed_web_lessons --publish` и `seed_web_resources --publish`. Для существующей базы применяется `update_html_course`. Флаг `--refresh-practice` применяется вручную для замены ранее установленных задач авторской версией. Команда сохраняет исходные записи в игнорируемой локальной копии и повторно не перезаписывает установленную редакцию. Закладки старого урока списков и его практики открывают объединённый урок и новый сборник. Формат восстановления страницы по результату сверяли по [каталогу Evol](https://evoll.netlify.app/1-html/mashq/indexuz) и присланному снимку с вложенными списками. Условия и код задач авторские. Историческая карта ниже поясняет происхождение тем.

## Короткие объяснения HTML 00–06 — 2026-11-11

Основной учебный источник — русские презентации HTML 01–06 из таблицы ниже. Определение списков взято из слайда владельца и дополнено простыми примерами в скобках. Сверены текстовые фрагменты по каркасу документа, тексту, спискам, путям, таблицам и формам. Подача экрана строится от названия и назначения к короткому примеру и видимому результату.

Списки начинаются с сопоставления двух результатов. На экранах таблиц `colspan` и `rowspan` выделены ячейки и добавлены подсказки со стрелками. В HTML 00 обновлены формулировки, существующие сцены показывают результат. Тексты RU/UZ хранятся в `backend/learning/content/web/html_explanations.txt`. Действующая база обновляется через `update_html_explanations`, новые установки получают текст из тех же исходников.

Синтаксис и поведение сверены по [WHATWG о списках и группировке](https://html.spec.whatwg.org/multipage/grouping-content.html), [таблицах](https://html.spec.whatwg.org/multipage/tables.html#attributes-common-to-td-and-th-elements), [формах](https://html.spec.whatwg.org/multipage/forms.html) и [описанию Live Server](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer).

## Практика и домашние задания HTML — 2026-11-11

В каждом уроке 01–06 вкладка «Практика» содержит исходные пять классных задач. Каталог HTML → «Задачи» показывает отдельные сборники «Домашнее задание» с пятью новыми упражнениями на урок. Задачи сохраняют формат образца, своего HTML и ручной самопроверки. В домашнем задании можно вернуться к связанному уроку.

Для существующей базы запустить `seed_html_homework --publish`. Новые установки получают домашние задания через `seed_web_resources --publish` после уроков. Классные материалы по прежним адресам остаются доступны одобренным ученикам. Каталог исключает их карточки и показывает новые домашние задания.

## Source review
Read text cached in source-materials/audit/extracted.json for exactly the six HTML and five CSS IDs below. No claim of a complete visual audit; image-only assignments/diagrams still need human inspection. HTML text review is recorded in HTML_REFERENCE.md. Evol CSS page was read as a presentation-format reference, not imported wholesale.

| Source ID | Actual topics | Use / corrections |
|---|---|---|
| 1ZvWPfDSWN7VeMuNmrVkcCI0pEjj_oucZYvNsK1Tz3t4 | HTML skeleton, browser, VS Code setup | Lesson 1; avoid OS-specific keyboard assumptions |
| 1MGrtyJ1MsDXnx82jMjVnKFSWNYtdKjmaKpf91JmtJjQ | paired/void tags, h1–h6, p/div/span, br/hr | Lesson 2; semantic headings; br not for layout spacing |
| 1ba6jZDvtkCVRuUMeShpM6RPhUWB__sWQOmZRV_dOxl0 | ul/ol/li, a, anchors | Lesson 3 |
| 1SnDRp60tbkGqKoY__8XymLJFiTKF_WjppDGAGkQiYvA | relative/absolute paths, img/alt/sizes | Lesson 4; pixel attributes without px |
| 1th3VO9UPMzJWGWYgqpWpva5ih1OwTeAad9Ovg_fjxAo | table sections, cells, colspan/rowspan | Lesson 5; spans belong to cells, modern borders via CSS |
| 1pzCenw21tr5gd-bOEEx9s6RfKxKWAfo7hLul_aBGsvI | form, input types, label, buttons, required, textarea, select | Lesson 6; add name/method/action, server validation |
| 1AeI1lB-kyGXrNA8wAdTnoP0rc2c0gPwjvE5ETCmYXjk | CSS anatomy, three inclusion methods, tag/class/ID/attribute selectors | Lessons 7–8; correct erroneous class selector #my-id to .class |
| 1rEKD9MmfLxcFjAPvItE2VHnagLH3pwLITyUZpjtRHt0 | fonts/text, line-height, background image/repeat/position/size/attachment | Lessons 9–10; font-size normal invalid, omit obsolete blink |
| 1VjI3v7c7-YYsFDCX7ognFkQIM8ym9DC_gsJgYfmRAaM | dimensions, border, margin/padding shorthand, opacity, hover/focus/active, transition | Lessons 10–12; percentage heights need definite containing height; preserve focus visibility |
| 1h4b-pYqzjJ6nmwat9kFkxH2odTMHC7DKrDepVZbS3EY | border-radius, shadow, keyframes | Radius/shadow brief in 11; advanced animation excluded from core backend preparation |
| 18w9zXPvPidiz6qXXOFNXDNnxsh0lr5GPmEnxbFpn3OY | float, display, flex direction/wrap/justify/align | Lessons 12–13; align-items is cross-axis alignment, not multi-line distribution; float not general page layout |

Supplementary practical topics not fully covered by slides: box-sizing, max-width, gap, cascade/specificity, basic positioning, media queries, accessible responsive forms; Grid optional overview. These are explicitly curriculum supplements, not claimed source content.

## 16 × 120 minutes — implemented sequence, owner requested completion

| # | Topic / measurable result | Main prerequisite |
|---|---|---|
| 1 | First document: save index.html, distinguish head/body, write h1/p | files/folders |
| 2 | Text, hierarchy, attributes, div/span: structure a short article | 1 |
| 3 | Lists and links: create contents with working anchors | 2 |
| 4 | File paths and images: link two pages and an accessible image | 3 |
| 5 | Tables: headers, sections and spans; style with CSS later | 2 |
| 6 | Forms: labels, names, input types, select/textarea, browser validation | 2–4 |
| 7 | CSS rule anatomy and inclusion: attach stylesheet correctly | 1–6 |
| 8 | Selectors, class/ID, cascade and specificity: diagnose a mismatched rule | 7 |
| 9 | Color/background: readable course card without unnecessary effects | 8 |
| 10 | Typography: font stack, size, weight, line-height and alignment | 8–9 |
| 11 | Box model: dimensions, max-width, padding/margin, border/radius, box-sizing | 8–10 |
| 12 | Display/overflow/states: inline vs block, focus/hover, accessible form styling | 6, 11 |
| 13 | Flexbox: parent/children, axes, direction, justify/align, gap/wrap | 11–12 |
| 14 | Basic positioning/z-index; optional simple Grid comparison | 11–13 |
| 15 | Responsive page: fluid widths and a small media query, no lost content | 11–14 |
| 16 | Integration: responsive course page with form, explain HTML/CSS decisions | 1–15 |

Different screen counts are intentional. Typical 120-minute pacing: recall/goal 10, explanation and prediction 25, teacher demo 20, guided practice 25, independent file work 30, review/summary 10. Lessons 1 and 13 contain self-contained reviewed-by-teacher candidates (11 and 12 screens); independent file tasks require classroom review, not automated code execution. These are the two functional examples before bulk authoring, not a claim all 16 lessons exist.

## Engine
Existing Content + translations + ordered LessonBlock reused; no new content model/admin redesign. config.slide_type selects concept/explanation/code/comparison/visualization/practice/summary. Existing block kinds retain semantics. Code field contains HTML; config.css contains CSS only; metadata validated with an allowlist. correct_answer stays server-only. Admin continues to edit block fields and RU/UZ translations as before.

PresentationLesson renders one screen at a time; Notes shows the same mounted screens vertically. Keeping screens mounted preserves laboratory/form state across mode changes. Indexed buttons, previous/next, scoped keyboard arrows (focus content, not inputs), screen progress and optional native fullscreen. Current screen saved as ?screen=lesson-slug:block-key and survives language changes. Registry uses stable html-tree/flexbox IDs; no executable component code in DB. Original Python LessonView is untouched.

HTML-preview extracted to shared HtmlPreview; external resources/form submission/scripts remain blocked. CSS is placed in isolated style with < escaped to prevent closing-style markup injection. Native iframe sandbox has no same-origin or scripts. Default browser Times font retained for faithful HTML rendering. Historical border=2 screenshot example explicitly labelled obsolete; modern styling shown in explanation as CSS.

HTML lesson → stable reference topic → related lesson/screen works via existing Content.related and validated public metadata. CSS topic links will be connected when the CSS reference is implemented in step 5; no dead links are shown.

## Current stage and next work
All 16 lessons are now implemented: 6 HTML + 10 CSS, 194 screens. Lessons 1/13 retained, fourteen added; see per-lesson PROGRESS.md ledger. Full backend and component tests plus mobile browser checks RU320/UZ390 passed. No missing lesson to resume. Next acceptance task: native UZ review and classroom/projector pilot. CSS reference remains separately scoped future work; no unrelated subjects/tasks/auth/home changes were made.

## Lesson content and execution
New lesson modules reside in content/web/, aggregated by web_course.py. screen/lesson helpers build the existing declarative structure; there is no React page per lesson. Each module includes an objective/prerequisite, progressive explanations, executable HTML/CSS examples, small comprehension practice, independent file work and a summary. The two previously implemented fixtures are imported unchanged. Screen counts deliberately vary (11–14); 120-minute sessions include teacher discussion, guided file work, independent practice and review, not merely reading slides. Timings need classroom validation.

Registered labs additionally support safe attribute edits, selector matching, CSS property choices and responsive iframe widths. Matching code and rendered output update together. Their descriptors have allowlisted properties/values; iframe isolation and CSP remain enforced. Preview width indicates actual rendered width, so a small device does not pretend to show a 640px viewport.

Supplementary accuracy check: contrast thresholds in lesson 9 were verified against [W3C WCAG 2.2 Understanding 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). This is a teaching explanation, not a claim the full application has received an accessibility audit.
