"""Original, bilingual lessons 04–47 for the existing ten-stage renderer."""
import ast
from pathlib import Path

from .checkpoints import course


ANSWERS = (
    200, 2, 1, 200, 2, 4, 2, 3, 1, 404, 1, 1, 1, 1, 302, 3, 64, 200,
    1, 200, 2, 1, 404, 302, 0, 405, 2, 405, 404, 2, 2, 0, 404, 404, 2,
    1, 3, 302, 3, 403, 404, 200, 404, 2,
)
LABS = {8: "table-keys", 10: "migration", 15: "table-keys", 16: "table-keys", 32: "ownership", 39: "pages", 43: "ownership"}
COMMANDS = {
    7: "python manage.py findstatic blog/site.css",
    8: "python lab/run_tables.py",
    9: "python manage.py makemigrations blog\npython manage.py migrate\npython manage.py shell",
    10: "python manage.py showmigrations blog\npython manage.py sqlmigrate blog 0002\npython manage.py migrate\npython manage.py shell",
    11: "python manage.py createsuperuser\npython manage.py runserver 127.0.0.1:8001",
    12: 'python manage.py shell -c "exec(open(\'lab/create_read.py\').read())"',
    14: 'python manage.py shell -c "exec(open(\'lab/update_delete.py\').read())"',
    15: "python manage.py migrate\npython manage.py shell",
    16: 'python manage.py shell -c "exec(open(\'lab/related.py\').read())"',
    17: "python manage.py shell",
    21: "python manage.py check\npython manage.py runserver 127.0.0.1:8001",
    22: "",
    24: 'python manage.py migrate\npython manage.py shell -c "exec(open(\'lab/demo_stories.py\').read())"',
    27: "python manage.py createsuperuser\npython manage.py runserver 127.0.0.1:8001",
    32: "python manage.py migrate\npython manage.py runserver 127.0.0.1:8001",
    34: "python -m pip install -r requirements.txt\npython manage.py migrate\npython manage.py runserver 127.0.0.1:8001",
    35: "python manage.py migrate\npython manage.py shell",
    37: "python manage.py migrate\npython manage.py runserver 127.0.0.1:8001",
    42: "python manage.py test press.test_models_forms",
    43: "python manage.py test press.test_access",
    44: "python manage.py check\npython manage.py test press",
    45: "python manage.py test press",
    46: "python manage.py test press.test_access.AccessTests.test_other_cannot_edit_or_delete\npython manage.py test press",
    47: "python manage.py check\npython manage.py test press",
}
DEFAULT_COMMAND = "python manage.py runserver 127.0.0.1:8001"
# Keep the read-along examples focused once views.py contains several unrelated handlers.
FOCUS = {
    4: "index", 5: "index detail", 13: "index detail", 16: "index", 18: "suggest", 19: "suggest", 20: "upload",
    26: "story_detail", 27: "story_create", 28: "story_edit", 29: "story_delete", 30: "signup",
    32: "story_detail story_create story_edit story_delete", 33: "profile profile_edit",
    34: "story_cover visible_story", 35: "story_detail", 36: "comment_create comment_delete discussion",
    37: "story_list", 38: "story_list", 39: "story_list", 41: "ProfileView", 44: "not_found",
}
EXTRA = {
    9: ("Shell · Python", 'from blog.models import Post\npost = Post(title="First Post", body="Hello")\nprint(post.pk)\npost.save()\nprint(post)'),
    10: ("Shell · Python", 'from blog.models import Post\npost = Post.objects.get(title="First Post")\nprint(post.pk, post.body, post.summary)'),
    15: ("Shell · Python", 'from blog.models import Category, Post\nnews, _ = Category.objects.get_or_create(name="News")\nPost.objects.create(title="First Post", body="Hello", category=news)\nnews.delete()'),
    17: ("Shell · Python", 'from blog.forms import TitleForm\nfor title in ("  News  ", "Hi", "Draft", ""):\n    form = TitleForm({"title": title})\n    if form.is_valid():\n        print(form.cleaned_data["title"])\n    else:\n        print(form.errors.as_text())'),
    21: ("Shell · Python", 'from blog.models import Category\nCategory.objects.get_or_create(name="News")'),
    32: ("Shell · Python", 'from press.models import Story\nprint(list(Story.objects.values_list("slug", "author_id")))'),
    35: ("Shell · Python", 'from press.models import Comment, Story\nstory = Story.objects.get(slug="first-story")\nComment.objects.create(story=story, body="Nice story")\nComment.objects.create(story=story, body="Good idea")'),
    39: ("Shell · Python", 'from press.models import Story\nfor n in range(1, 7):\n    Story.objects.get_or_create(slug=f"guide-{n}", defaults={\n        "title": f"Guide {n}", "body": "Read more", "published": True,\n    })'),
}


def focus_code(path, code, number):
    names = FOCUS.get(number)
    if not names or not path.endswith("/views.py"):
        return code
    lines = code.splitlines()
    functions = {node.name: node for node in ast.parse(code).body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}
    chunks = []
    for name in names.split():
        node = functions[name]
        start = min([node.lineno, *(decorator.lineno for decorator in node.decorator_list)])
        chunks.append("\n".join(lines[start - 1:node.end_lineno]))
    return "\n\n\n".join(chunks)


def load_rows(filename):
    lines = (Path(__file__).with_name(filename)).read_text(encoding="utf-8").strip().splitlines()
    if len(lines) % 3:
        raise ValueError(filename)
    for offset in range(0, len(lines), 3):
        number, slug = lines[offset].split()
        ru, uz = (line.split("¦") for line in lines[offset + 1:offset + 3])
        if ru.pop(0) != "RU" or uz.pop(0) != "UZ":
            raise ValueError(slug)
        yield int(number), slug, ru, uz


def build_lessons(block, lesson, first_prerequisites):
    previous = first_prerequisites
    for filename in ("fundamentals.txt", "publishing.txt"):
        for number, slug, ru, uz in load_rows(filename):
            title, goal, architecture, explanation, action, result, practice, question, followup = ru
            uz_title, uz_goal, uz_architecture, uz_explanation, uz_action, _, uz_practice, uz_question, uz_followup = uz
            changes = [name for name in course.changes[number] if course.snapshots[number][name]]
            names = ", ".join(changes)
            primary = next((name for name in changes if name.endswith(("views.py", "forms.py", "models.py"))), changes[0] if changes else "")
            if number == 10:
                primary = "blog/migrations/0002_post_summary.py"
            if number == 34:
                primary = "press/forms.py"
            examples = []
            for name in changes:
                full = course.snapshots[number][name]
                excerpt = focus_code(name, full, number)
                is_excerpt = excerpt != full
                examples.append(block(
                    f"example-{len(examples) + 1}", "implementation", name, name,
                    "\n\n".join(filter(None, (
                        explanation if name == primary else "",
                        "Фрагмент для разбора. Полный файл с импортами находится в ZIP урока." if is_excerpt else "Полный файл. Путь указан над кодом.",
                    ))),
                    "\n\n".join(filter(None, (
                        uz_explanation if name == primary else "",
                        "Tahlil uchun parcha. Importlari bor to‘liq fayl dars ZIP arxivida." if is_excerpt else "To‘liq fayl. Yo‘l kod ustida ko‘rsatilgan.",
                    ))),
                    code=excerpt, file=name,
                ))
            if number in EXTRA:
                label, code = EXTRA[number]
                examples.append(block("shell-example", "implementation", "Пример для Django shell", "Django shell uchun namuna",
                    "Скопируйте блок в уже открытый Django shell. Для опыта используйте учебную базу.",
                    "Blokni ochilgan Django shell ga qo‘ying. Tajribada o‘quv bazasidan foydalaning.", code=code, file=label))
            if number == 16:
                examples.append(block("many-to-many", "implementation", "Категория и несколько тегов", "Kategoriya va bir nechta teg",
                    "ForeignKey подходит для одной категории. У тегов другое правило: у статьи много тегов, и тег встречается в разных статьях. Для ManyToManyField Django создаёт промежуточную таблицу с парами ключей. Вариант ниже пробуйте в копии: вставьте поле в Post, примените миграцию, сохраните оба объекта и вызовите post.tags.add(tag). Наш основной проект пока оставляет категорию.",
                    "ForeignKey bitta kategoriya uchun mos. Teg qoidasi boshqa: maqolada ko‘p teg bo‘ladi, teg turli maqolalarda uchraydi. ManyToManyField uchun Django kalit juftliklari bilan oraliq jadval yaratadi. Buni nusxada sinang: maydonni Post ichiga qo‘shing, migratsiyani qo‘llang, ikkala obyektni saqlab post.tags.add(tag) ni chaqiring. Asosiy loyihada hozircha kategoriya qoladi.",
                    code='class Tag(models.Model):\n    name = models.CharField(max_length=40, unique=True)\n\n\n# Add inside Post after defining Tag:\n# tags = models.ManyToManyField(Tag, blank=True, related_name="posts")', file="blog/models.py"))
            if not examples:
                examples.append(block("assemble", "implementation", "Соберите цепочку сами", "Zanjirni mustaqil yig‘ing",
                    "Начните с маршрута и проверьте форму. Затем переходите к записи и шаблону. Останавливайтесь после каждого шага и проверяйте изменение.",
                    "Marshrut va formadan boshlang. Keyin yozuv va shablonga o‘ting. Har qadamdan keyin o‘zgarishni tekshiring."))
            setup = (
                f"Продолжите после «{previous[0]}». Откройте отдельный учебный проект на Django 5.2 и выполняйте команды рядом с manage.py. Для python используйте окружение проекта. В ZIP есть команды для macOS и Windows.",
                f"«{previous[1]}» dan keyin davom eting. Alohida Django 5.2 loyihasini ochib, buyruqlarni manage.py yonida bajaring. python uchun loyiha muhitidan foydalaning. ZIP ichida macOS va Windows buyruqlari bor.",
            )
            commands = COMMANDS.get(number, DEFAULT_COMMAND)
            blocks = [
                block("goal", "goal", title, uz_title, goal, uz_goal),
                block("before", "prerequisites", "Перед началом", "Boshlashdan oldin", *setup),
                block("flow", "architecture", "Как это работает", "Bu qanday ishlaydi", architecture, uz_architecture, lab=LABS.get(number, "")),
                block("files", "files", "Карта изменений", "O‘zgarishlar xaritasi",
                      f"Откройте из корня учебного проекта: {names}." if names else "Для этой проверки используем текущие blog/urls.py, blog/views.py и шаблоны blog.",
                      f"O‘quv loyihasi ildizidan oching: {names}." if names else "Bu tekshiruvda joriy blog/urls.py, blog/views.py va blog shablonlaridan foydalanamiz."),
                *examples,
                block("explain", "explanation", "Перед запуском", "Ishga tushirishdan oldin",
                      explanation if not primary else "Предскажите результат до запуска. " + question,
                      uz_explanation if not primary else "Ishga tushirishdan oldin natijani taxmin qiling. " + uz_question),
                block("run", "execution", "Запустите и проверьте", "Ishga tushiring va tekshiring", action, uz_action, code=commands, file="Terminal" if commands else ""),
                block("result", "result", "Ожидаемый результат", "Kutilgan natija",
                      "Сверьте вывод и состояние после действий из предыдущего блока.",
                      "Oldingi blok amallaridan keyingi chiqish va holatni solishtiring.", code=result.replace(" / ", "\n"), file="Expected"),
                block("try", "practice", "Практика в проекте", "Loyihadagi mashq", practice, uz_practice),
                block("check", "practice", "Проверьте себя", "O‘zingizni tekshiring", question, uz_question, answer=ANSWERS[number - 4]),
                block("next", "project", "Куда это ведёт", "Keyingi bog‘lanish", followup, uz_followup),
            ]
            yield lesson(number, f"django-{number:02}-{slug}", title, uz_title, goal, uz_goal, *setup, goal, uz_goal, blocks)
            previous = title, uz_title
