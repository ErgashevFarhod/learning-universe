"""2026-11-14 owner-approved additions to HTML lessons 02, 03 and 05.

Text formatting tags, comments, lorem, link targets, semantic layout and the
login form walkthrough from the teacher's own slides (html-02, html-03, html-06).
Screen text lives in html_explanations.txt; here only code, order and kind.
"""
from ..web_lessons import screen
from .common import check

# Lesson 02: (key after which to insert, block)
TEXT_ADDITIONS = [
    ('whitespace', screen('lorem', 'explanation', '', '')),
    ('attributes', screen('comments', 'code', '', '',
        '<h1>Book Club</h1>\n<!-- This note is only for the author -->\n<p>We meet on Friday.</p>\n<!-- <p>Old text is hidden</p> -->',
        topics=('text-comment',))),
]

FORMATTING = [
    screen('formatting', 'concept', '', '',
           '<p>Buy <b>two</b> books.</p>\n<p>Do <strong>not</strong> close the door.</p>\n'
           '<p>The word <i>hello</i> is English.</p>\n<p>Please read <em>this</em> page.</p>\n'
           '<p><u>Underlined</u>, <s>crossed out</s> and <mark>marked</mark> text.</p>',
           topics=('text-format',)),
    screen('bold', 'comparison', '', '',
           '<p>Buy <b>two</b> books.</p>',
           other_html='<p>Do <strong>not</strong> touch the wire.</p>',
           topics=('text-format',)),
    screen('italic', 'comparison', '', '',
           '<p>The word <i>hello</i> is English.</p>',
           other_html='<p>Please read <em>this</em> page.</p>',
           topics=('text-format',)),
    screen('price', 'code', '', '',
           '<p>Price: <s>10$</s> <mark>7$</mark></p>\n<p><u>Sale</u> ends on Friday.</p>',
           topics=('text-format',)),
    screen('small-sub-sup', 'code', '', '',
           '<p>Water is H<sub>2</sub>O.</p>\n<p>Area: 5 m<sup>2</sup></p>\n<p>2<sup>3</sup> = 8</p>\n<p><small>Price without delivery.</small></p>',
           topics=('text-small',)),
    check('crossed', '', '', 10,
          'Тег s зачёркивает только то, что стоит внутри него: <s>10$</s>.',
          's tegi faqat ichidagi narsani chizib qo‘yadi: <s>10$</s>.'),
]

LINK_ADDITIONS = [
    screen('target', 'comparison', '', '',
           '<a href="https://example.com">Open here</a>',
           other_html='<a href="https://example.com" target="_blank">Open in a new tab</a>',
           topics=('links-target',)),
    screen('file-link', 'code', '', '',
           '<a href="about.html">About the club</a>\n<a href="images/course.svg">Open the picture</a>',
           topics=('media-paths',)),
]

LANDING = (
    '<header>\n'
    '  <img src="images/logo.svg" alt="logoipsum">\n'
    '  <nav>\n'
    '    <a href="#">Home</a>\n    <a href="#">Features</a>\n    <a href="#">Pricing</a>\n    <a href="#">Blog</a>\n'
    '  </nav>\n'
    '  <button>Get Started</button>\n'
    '</header>\n'
    '<main>\n'
    '  <section>\n'
    '    <h1>Grow your subscription business</h1>\n'
    '    <p>Outcome-centered products that reduce churn, optimize pricing, and grow your subscription business end-to-end.</p>\n'
    '    <button>Get Started</button>\n'
    '    <button>Try</button>\n'
    '    <img src="images/skater.png" alt="Boy on a skateboard">\n'
    '  </section>\n'
    '</main>\n'
    '<footer>\n'
    '  <img src="images/logo.svg" alt="logoipsum">\n'
    '  <nav>\n'
    '    <a href="#">Support</a>\n    <a href="#">Premium</a>\n    <a href="#">Pricing</a>\n    <a href="#">Blog</a>\n'
    '  </nav>\n'
    '</footer>'
)

SEMANTIC = [
    screen('semantic-why', 'visualization', '', '', LANDING, lab='semantic-map', topics=('document-semantic',)),
    screen('semantic-layout', 'code', '', '', LANDING, topics=('document-semantic',)),
    screen('semantic-backend', 'explanation', '', ''),
]

LOGIN = [
    screen('login-fields', 'code', '', '',
           '<form>\n  <p>\n    <label for="email">Email</label>\n    <input type="email" id="email" name="email">\n  </p>\n'
           '  <p>\n    <label for="password">Password</label>\n    <input type="password" id="password" name="password">\n  </p>\n</form>',
           topics=('form-label',)),
    screen('login-remember', 'code', '', '',
           '<p>\n  <input type="checkbox" id="remember_me" name="remember_me">\n  <label for="remember_me">Remember me</label>\n</p>',
           topics=('form-choice',)),
    screen('login-form', 'code', '', '',
           '<form>\n  <p>\n    <label for="email">Email</label>\n    <input type="email" id="email" name="email" required>\n  </p>\n'
           '  <p>\n    <label for="password">Password</label>\n    <input type="password" id="password" name="password" required>\n  </p>\n'
           '  <p>\n    <input type="checkbox" id="remember_me" name="remember_me">\n    <label for="remember_me">Remember me</label>\n  </p>\n'
           '  <button type="submit">Submit</button>\n  <button type="reset">Reset</button>\n</form>',
           topics=('form-buttons',)),
]


def insert_after(blocks, pairs):
    for after, block in pairs:
        index = next(i for i, b in enumerate(blocks) if b['key'] == after)
        blocks.insert(index + 1, block)


def apply(text_lesson, paths_lesson, forms_lesson):
    insert_after(text_lesson['blocks'], TEXT_ADDITIONS)

    blocks = paths_lesson['blocks']
    blocks[0:0] = FORMATTING
    index = next(i for i, b in enumerate(blocks) if b['key'] == 'absolute')
    blocks[index + 1:index + 1] = LINK_ADDITIONS
    index = next(i for i, b in enumerate(blocks) if b['key'] == 'summary')
    blocks[index:index] = SEMANTIC
    paths_lesson['ru'].update(
        title='03 · Текст, пути и изображения',
        summary='Выделим важные слова в тексте, свяжем страницы и картинки путями и соберём страницу из семантических блоков.',
        objectives='Различать b/strong и i/em, применять u, s, mark, small, sub, sup; разрешать ./ и ../; использовать img/src/alt, target и header/nav/main/section/footer.',
    )
    paths_lesson['uz'].update(
        title='03 · Matn, yo‘llar va rasmlar',
        summary='Matndagi muhim so‘zlarni ajratamiz, sahifa va rasmlarni yo‘llar bilan bog‘laymiz va sahifani semantik bloklardan yig‘amiz.',
        objectives='b/strong va i/em farqini bilish, u, s, mark, small, sub, sup ni qo‘llash; ./ va ../ ni aniqlash; img/src/alt, target va header/nav/main/section/footer dan foydalanish.',
    )

    blocks = forms_lesson['blocks']
    index = next(i for i, b in enumerate(blocks) if b['key'] == 'summary')
    blocks[index:index] = LOGIN
