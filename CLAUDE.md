# Learning Universe — context for Claude Code

Read `AGENTS.md` first (project rules and the full history of approved decisions), then the latest entries of `docs/PROGRESS.md`.

## Who and what
- Owner: a backend teacher at a training centre. The site is his classroom tool + students' self-study (RU and Uzbek Latin).
- Course order: HTML0 (free) → HTML 01–06 → CSS → Bulma → Python 01–23 → OOP 01–05 → Django. 96 sessions × 2h (~6 reserve).
- Built earlier with Codex. The full Codex session was read on 2026-11-14 (chatgpt.com/s/cx_6af7542f13cc8191ad54ea776e5e82b0) — no need to re-read it; its decisions are below and in AGENTS.md.

## How the owner wants lessons written
- His own RU Google Slides are the base and may be copied; make them clearer, not fancier.
- No philosophy. "**Term** (plain words in brackets)", then code, then result. «Запомните…» hooks where things get confused.
- **Only what is already taught (owner, 2026-12-04):** examples on slides and in tasks use nothing from later lessons (no padding/margin before the box-model lesson, etc.). Tasks: 1 = the new topic, 2 = the same page continued and a bit harder, 3 = something interesting that uses EVERYTHING learned so far (not just the new topic, not a plain value swap). CSS 01–06 tasks follow this (content/web/css_tasks_cumulative.py). Practice and homework must be COMPLETELY different (other page, other idea), not the same widget twice.
- Code examples use simple English text; prose is RU/UZ. No CSS in HTML lessons' examples (except given table borders).
- Lesson «Практика» = class work. Section «Задачи» = homework and must be DIFFERENT tasks (Evol-style: realistic page, short statement, «Помощь: теги»).
- OOP: material (owner's PDF «Классы и ООП в Python») is good — keep it, add nothing extra (no decorators, private names, ABC). Since 2026-11-14 the owner allows improving explanations, visuals and tasks, lesson by lesson with his «да».
- Python: content/order from Stepik «Поколение Python», explanation style of the OOP PDF. Gaps from his slides were filled 2026-11-14 (owner excluded recursion, dict comprehensions, «Zen of Python»).
- CSS scope (owner): NO float, sticky/fixed, z-index, rem/em, overflow-wrap, @keyframes/animation, attribute selectors, detailed cascade (but specificity (id, class, tag) IS taught in CSS 02 since 2026-11-25); grid only as one intro screen. YES variables, margin: 0 auto, transform, box-shadow, flex + gap + wrap, hover/transition. The owner's logoipsum mock-up (frontend/src/assets/html03/landing.jpg, his own illustrations) is the through-project: HTML 03 semantic map → CSS 10 final.
- Semantics as taught: header = whole top strip (logo, nav, button); nav = only the menu links; several nav allowed (footer has one).

## Mandatory self-check (owner rule, 2026-11-14) — do it automatically, every time
1. **Style.** Every new/edited lesson screen and task: no «philosophical» headings; «**term** (plain words)», code, result, «Запомните…»; code and key words marked with `` ` `` / `**`. Re-read your text against this before installing.
2. **«Да» first.** Before any big change (new lessons, rewriting a section, replacing tasks, redesign) send the owner a short table «что / где / зачем» and wait for his explicit «да». Small fixes he directly asked for can be done at once.
3. **Don't touch accepted work.** OOP 01–05 and lessons he already reviewed/accepted are not rewritten; only additions he approved. Check `git diff --stat` before committing that nothing else changed.

## Working routine that the owner liked
1. Audit against his slides (`source-materials/slides/...`) and the DB, then send a short table «что добавить и зачем»; implement only after his «да».
2. Add, don't rewrite approved content (OOP, accepted lessons). Back up the DB first; content commands are idempotent and write a JSON backup.
3. Run every code example/solution and compare the output; use only constructs already taught by that lesson.
4. Check visually in Chrome (Claude in Chrome is connected; he is logged in on 127.0.0.1:5173). He spots misalignment quickly.
5. Update docs/PROGRESS.md, then commit + push. Answer him in short Russian.

## Pitfalls already found (don't repeat)
- Preview sanitizer (frontend/src/HtmlPreview.tsx) has a tag allowlist — a missing tag deletes the element WITH its text. `url(images/course.svg)` in CSS maps to the demo picture.
- Markup `**bold**` / `` `code` ``: HTML/CSS lessons use HtmlLessonText, tasks use TaskText (auto-highlights code), Python/OOP use OopInlineText. Single `*italic*` is not supported.
- displayTitle offsets: CSS stored 07–16 → shown 01–10; store titles with the stored number.
- Lesson block keys must be unique per lesson (DB constraint). Lab controls are allowlisted in backend/learning/web_content.py.
- Python inline-practice solutions must be registered in the lesson module `SOLUTIONS` (gaps.py does it).
- Django: rebuild by the 23 Uzbek "iteration" slides (5 basics + 7 blog + 11 e-commerce); the owner is still learning Django himself, so lessons must be step-by-step. Not started yet — needs his go-ahead per part.

## Sources (local, gitignored)
- `source-materials/slides/ru/*.pdf` — 48 RU slide decks (html, css, python, oop, django); manifest `docs/source-manifest.json`.
- `source-materials/slides/uz/*.pdf|txt` — 23 UZ Django decks; manifest `docs/source-manifest-uz.json`.
- Render a PDF page for viewing: `swift` + PDFKit (no poppler installed); see the HTML audit in PROGRESS for the approach.

## Status (2026-11-14)
- HTML 01–06 audited against slides and extended (text formatting, comments, lorem, target, semantic tags on the owner's logoipsum mock-up, login form). Commands: `update_html_additions`, `update_html_homework --lesson N`.
- All 30 HTML homework tasks redesigned (`content/web/html_homework_v2.py`).
- HTML forms (owner 2026-11-20): NO fieldset/legend. Form code always in the login-form style: each field in its own `<p>`, `label for` + `id`, one tag per line. Attribute/type overviews as one-line lists like his slides. `update_html_forms` installs it.
- CSS 01–10 rewritten + Practice/homework (3+3): `update_css_lesson --lesson N`, `update_css_tasks`.
- CSS code slides (owner 2026-11-25): HTML always a full VS Code page (DOCTYPE, head + link style.css, body), body lines green via config.added / comparison_added (content/web/css_pages.py); boxes labelled index.html / style.css. Install: `update_css_pages` (keeps block IDs). Use `added` for green lines in other web slides too.
- Python: gap sections (`content/python/gaps.py`, `add_python_details`) and new homework tasks 1–5 in all 23 lessons (`python_tasks/homework.py`, `update_python_homework`).
- Bulma 01–02 revised 2026-11-14 (content/bulma_revision.py, `update_bulma`): Теория/Практика format, practice bulma-practice-01/02, homework texts, 21 reference entries. Awaiting owner review in class.
- Django 01 rewritten 2026-11-14 (content/django/lesson01_v2.py, `update_django_lesson01`): notes format; environment = `uv venv` (.venv) + activation + `uv pip install django`, short commands after activation (uv init/uv run NOT used, no uv run hints in 02+); PowerShell fix once per PC, CMD has no such error; port 8000; project academy/config (renamed from learning_blog 2026-11-17). Owner decisions: HTML/CSS format for Django; new lessons replace old ones one by one; 02+ still old Codex (they use port 8001).
- OOP 01 revised 2026-11-14 (content/oop/lesson01_revision.py, `update_oop_lesson01`): owner allowed changing explanations/visuals/tasks (PDF is his own and good; keep its material, no extras like decorators/private/ABC; keep __new__). New visuals OopVisuals.tsx, class practice oop-practice-01 = PDF tasks, new homework. OOP 02–05 revised the same day (lesson0N_revision.py, `update_oop_revision`). Awaiting owner review in class.
- Django 01 screen 10 (startproject) has a «С точкой / Без точки» toggle in the files visual (owner asked, 2026-11-14). Owner said Django 01 is now clear.
- **Django resumed 2026-11-15.** Plan agreed with the owner: 22 topics × 2 sessions (lesson+«Практика» / «Практикум» alone in a new project) + 3 final-project sessions = 47. Build in parts: it1 (02–05) → blog (7) → shop (11); ask the owner only where a choice affects later lessons, decide the rest and explain in the report. Django 02 done (lesson02_v2.py, `update_django_lesson02`; templates/ in project root + DIRS); rebuilt 2026-11-17: project academy / app courses, 16 screens (separate «templates folder» screen) built along the request chain (template → view → courses/urls.py → include in config/urls.py → second page without touching config), visual `url-chain`. Django lessons 03+ PAUSED 2026-11-15 by the owner: they first study Django themselves with a guide in `~/main/django-guide` (separate folder, own CLAUDE.md; part 1 = it1-02…05, project academy). Build a lesson only when the owner asks; then Django 03 = UZ it1-03 in the same pattern. Guide findings to reuse in lessons: get_object_or_404 instead of get; redirect+messages instead of the slide's is_success flag (slide form is bound on GET → shows «required» errors, F5 resubmits). Pending questions for later: Bootstrap vs Bulma in it3; unpublish Codex lessons without a pair; what fills spare sessions.
- NEXT after OOP: Django by the 23 Uzbek slides — see «Django: context and open questions» below.

- **Django through-project (owner, 2026-11-16/17):** part 1 = one learning-centre project `academy` (app `courses`) growing lesson by lesson; blog (it2) and shop (it3) stay separate projects as in the slides. Order chosen by the owner = «skeleton first, then data» (itProger / his guide), 6 topics × 2 = 12 sessions (+2 from reserve): 01 env → 02 app, plain-HTML templates, view, app urls.py + include (chain) → 03 base.html + extends/block, static, name + {% url %} (first half of it1-04) → 04 context → model Course → migrations → admin → data from DB (it1-03) → 05 course page + media (second half of it1-04) → 06 Student (ForeignKey) + enrolment form (it1-05). 47 total was 22 topics × 2 + 3 final; now part 1 takes 12.
- **Owner principle (2026-11-17): understanding over copying.** Explain the logic and the chain (why each file exists, where a request goes), let students find which link broke; slides may be reordered/changed with his agreement.

## Django: context and open questions
- **Owner's own level** (GPT review of his project 4.zip, 2026-10-20): ≈ start of itProger Django lesson 6. Has: project + app, two-level urls.py, views with render(), layout.html + extends/block, static + Bootstrap, named routes + {% url %}. Not yet: context data in templates, models, admin, migrations, forms, CRUD. He learns from these lessons too → every step: file path, full code, key lines explained, what to see in the browser.
- **Sources compared:**
  - RU slides django-01…28 (`source-materials/slides/ru/django-*.pdf`): academy site (1–6) → blog (7–18) → shop (19–28), function-based views, Bulma in 22.
  - UZ slides (`source-materials/slides/uz/django-it*-*.pdf/.txt`, manifest docs/source-manifest-uz.json) — newer, NOT a translation of RU: it1 (5) basics: intro/pip/venv; project/MVT/app/template; model/DB/admin/superuser; static/DRY/{% block %}/url; forms/ForeignKey. it2 (7) Blog: Article+slug list/detail; signup/login/logout; ModelForm create + author; edit/delete only by author; search/filter; like/dislike; comments. it3 (11) multi-vendor e-commerce: CustomUser+roles; profile/avatar/LoginRequiredMixin/media/messages; password reset/change; catalog category/product/images CBV; seller-only CRUD + mixins; search/filter/sort/pagination; cart in DB; checkout/order/stock; seller orders/status; reviews after delivery. Uses Bootstrap.
  - Current site: 47 Codex lessons (fundamentals + «Reading Room» publishing project), ten-part DjangoLessonView, runnable checkpoints in examples/django-course, 47 tasks, 38 reference entries. Codex claimed «28 Uzbek Django slides» — wrong, those are Russian.
- **Questions to ask the owner before building (get answers, then a plan table, then «да»):**
  1. Allocation: the plan has 47 Django sessions (21 + 23 + 3) but the UZ course has 23 decks. 1 deck = 1 lesson (and what fills the rest: practice/projects/reserve), or ~2 sessions per deck?
  2. The 47 existing Codex lessons: archive (unpublish) when replaced, or keep some (which)?
  3. Iteration-3 front-end: keep Bootstrap as in the slides, or Bulma (students learned Bulma)?
  4. Keep the ten-part DjangoLessonView format and downloadable runnable checkpoints, or switch to the HTML/CSS-style «Теория / Практика»?
  5. Tasks/reference for Django: redo per new lessons (practice ≠ homework, teacher solutions)?
  6. Start with iteration-1 only and review it in class before continuing? (recommended) First step = send the owner a plan for iteration-1 (5 lessons: intro/pip/venv; MVT/app/template; model/admin; static/DRY/block/url; forms/ForeignKey) and get his «да». Existing 47 Codex Django lessons stay until replaced. Bootstrap→Bulma swap in iteration-3 not yet confirmed.

## Other open points (not decided yet)
- All Uzbek texts written 2026-11-14 are by Claude — not yet proof-read by a native speaker; tell the owner when relevant.
- Deployment not done: options discussed earlier = director's server (preferred if it has Linux/VPS + HTTPS + PostgreSQL + backups) or paid Render; free tier only for demos. Code goes via GitHub; the DB (accounts) is migrated separately. See docs/DEPLOY_PILOT.md. Don't deploy without the owner.
- Ideas offered for luring students into free lesson 0, NOT approved yet: badge «Урок 0 — бесплатно» on the HTML «Уроки» card; hint in the login dialog for guests; a short Telegram link to lesson 0.

## Accounts
- `farhod` = owner, superuser since 2026-11-25. Teachers: `manage.py make_teacher <username>` (group «Учителя» + staff + approves site access, also for users created by hand in /admin) → teacher solutions + task export (.docx / Google Docs copy; Python, OOP, HTML, CSS). `farhod_review` = older teacher account.

## Running
- Backend: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000`
- Frontend: `cd frontend && npm run dev -- --port 5173 --strictPort`
- Tests: `backend/.venv/bin/python backend/manage.py test learning` (with the env vars above); `cd frontend && npx vitest run`. `src/WebCourse.test.tsx` fails since before 2026-11-14 (known, unrelated).
- Always back up `backend/local.sqlite3` to `backend/local-backups/` before DB content commands.

## Git / GitHub
- Remote: https://github.com/EF7AI/learning-universe (PRIVATE), branch `main`. `gh` CLI is logged in as EF7AI.
- Commit author for this repo: EF7AI with the GitHub noreply email (the account blocks pushes with its real email).
- When the owner says «сохрани в git и отправь»: check `git status` for secrets (DB, .env, slides are gitignored), commit with a clear message, `git push`.
