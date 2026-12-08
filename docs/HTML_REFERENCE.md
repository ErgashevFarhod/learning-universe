# HTML reference — 2026-10-26

User requested HTML → Справочник using six presentations to select a shorter backend-oriented subset of Evol's HTML catalog. Implemented 24 original bilingual entries (not copied Evol prose/examples), grouped into document, text, lists/links, paths/images, tables, forms. Layout follows the requested explanation + code + rendered result format; Learning Universe palette/fonts retained.

## Sources and scope
Read the locally cached extracted text for these exact six IDs from the initial source audit. No refetch needed; this is a text review, not a full visual audit of slide screenshots or exercises.

| Slide source ID | Topic | Reference keys |
|---|---|---|
| 1ZvWPfDSWN7VeMuNmrVkcCI0pEjj_oucZYvNsK1Tz3t4 | HTML introduction, document structure | document-structure |
| 1MGrtyJ1MsDXnx82jMjVnKFSWNYtdKjmaKpf91JmtJjQ | tags, metadata, headings, paragraphs, containers, breaks | document-metadata, text-* |
| 1ba6jZDvtkCVRuUMeShpM6RPhUWB__sWQOmZRV_dOxl0 | lists and anchors | links-* |
| 1SnDRp60tbkGqKoY__8XymLJFiTKF_WjppDGAGkQiYvA | paths and img | media-* |
| 1th3VO9UPMzJWGWYgqpWpva5ih1OwTeAad9Ovg_fjxAo | tables, groups, cell spans | table-* |
| 1pzCenw21tr5gd-bOEEx9s6RfKxKWAfo7hLul_aBGsvI | forms, fields, buttons, attributes | form-* |

Evol reviewed via https://evoll.netlify.app/1-html/dars/code_uz (linked from root Kodlar). The displayed screenshot also grounds the requested layout. Do not reproduce its full catalog or copyrighted explanations. Excluded frontend-heavy formatting/media widgets not in these six slide topics; less relevant input variants (color/month/week/image etc.) omitted. Viewport, name/action/method/enctype and accessibility notes added as small practical clarifications for Django developers. No curriculum allocation changes.

Corrections to source text: DOCTYPE is a declaration; headings convey hierarchy, not merely font size; br is not a spacing system; img width/height attributes take pixel numbers without px; th can be a row heading outside thead; colspan/rowspan belong to cells; table border attribute not taught; input image is not an image upload control; name needed for submitted fields; password type is not encryption; server validation remains necessary.

## Implementation and editing
- Authoring fixture: backend/learning/content/html_reference.py, stable Content slug html-reference.
- Seed: `DJANGO_DEBUG=1 LU_SQLITE=1 backend/.venv/bin/python backend/manage.py seed_html_reference --publish` for local reviewer availability. Defaults to draft without flag. Never overwrites existing editor changes or publication state.
- Locally published to approved accounts at owner's request; UI explicitly says version for review. Does not indicate public release or completed linguistic review.
- Existing Content/ContentTranslation/LessonBlock/BlockTranslation models and private detail API; no migration. Each code block is one entry; first line of translated text is syntax/title, remaining text explains; hint stores caution. Code shared between RU/UZ. Group is stable key prefix.
- `/#/html/reference` and `/#/html/reference/html-reference` show ReferenceView; other subjects unchanged.
- Search matches explanation, tag/code, caution; topic filters; keyboard-native disclosure buttons; copy and reset; two columns collapse below 850px.
- Preview parses only allowed body tags/attributes, strips scripts, event handlers, external href/src and form destinations. sandbox="" + CSP default-src none, form-action none, no same-origin/scripts/popups. No eval. Internal anchors preserved. Known original image fixture injected only for images/course.svg. Code shown/copied remains unchanged. Native field interaction works, submit is intentionally blocked. Metadata examples show body only; notes explain this limitation.
- Access checked on API, language/status changes and visibility refresh; no protected text in JS bundle.

## Validation and limits
25 backend tests passed; 19 frontend tests passed; production build passed. Tests cover RU/UZ, current approval/revocation, no-store, idempotent seed/editor preservation, missing translations, filtering, iframe isolation and resource stripping. Browser login and real br preview verified at desktop size. Mobile stacking implemented in CSS; no device-size browser check performed. Uzbek native-speaker review and full visual audit of source slides remain pending. This reference does not complete the lesson/task sections or the 96-session course.

## Revision 2 / teaching-engine integration (2026-10-26)
The interrupted preceding turn upgraded the unchanged local revision-1 fixture to 39 entries: document, container, list, table and select elements are separate rows. `--upgrade` refuses nonmatching/edited fixtures rather than overwriting teacher edits. Screenshot table markup including caption and border=2 now renders faithfully; legacy border is explicitly labelled obsolete in both languages and modern CSS alternatives are shown in the note. Existing records, translations and search/filter/copy functions retained.

HtmlPreview.tsx now owns the shared sandbox document builder and code display; ReferenceView re-exports previewDocument for compatibility. CSS injection escapes <, including attempted closing style tags. Table caption/border are allowlisted for the labelled historical example. Direct /#/html/reference/html-reference/topic-key opens and scrolls to an article; related published lessons link back to their earliest matching screen. Related drafts/incomplete records are excluded. Only HTML source topics with implemented lessons show lesson links.
