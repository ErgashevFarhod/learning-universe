"""CSS lessons: every example is shown as a full standard page (owner, 2026-11-25).

The HTML box shows the VS Code template (!DOCTYPE, head with meta/title and the link to style.css, body).
Lines written inside body are marked green (config.added / config.comparison_added); the CSS box is style.css.
Examples that already are full pages (CSS 01 way 2 and way 3) are left as they are.
"""
HEAD = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Document</title>\n')
LINK = '  <link rel="stylesheet" href="style.css">\n'


def full_page(body):
    """Return (page, added line numbers) for a body fragment."""
    lines = ['  ' + line if line else line for line in body.strip('\n').split('\n')]
    top = (HEAD + LINK + '</head>\n<body>\n').count('\n')
    page = HEAD + LINK + '</head>\n<body>\n' + '\n'.join(lines) + '\n</body>\n</html>'
    return page, list(range(top + 1, top + len(lines) + 1))


def as_pages(lesson):
    for block in lesson['blocks']:
        config = block['config']
        if block['kind'] == 'code' and block['code'] and not block['code'].startswith('<!DOCTYPE'):
            block['code'], config['added'] = full_page(block['code'])
        if config.get('comparison_html') and not config['comparison_html'].startswith('<!DOCTYPE'):
            config['comparison_html'], config['comparison_added'] = full_page(config['comparison_html'])
    return lesson
