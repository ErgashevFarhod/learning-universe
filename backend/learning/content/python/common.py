from textwrap import dedent


def exercise(key, ru, uz, solution, expected, starter='', stdin=None, files=None):
    data=dict(id=key,prompt_ru=ru,prompt_uz=uz,starter=starter,expected_output=expected)
    if stdin is not None: data['sample_input']=stdin
    if files is not None:data['files']=files
    return data,dedent(solution).strip()


def section(key, ru, uz, code='', output=None, tasks=(), error=None, stdin=None, files=None):
    config={'lesson_format':'python-notes'}
    if output is not None: config['output']=output
    if stdin is not None: config['stdin']=stdin
    if files is not None:config['files']=files
    if error: config['expected_error']=error
    if tasks: config['inline_practice']=[item[0] for item in tasks]
    return dict(key=key,kind='theory',ru=ru,uz=uz,code=dedent(code).strip(),config=config,
                visualization='',correct_answer='',hint_ru='',hint_uz='')


def check(key, ru, uz, code, answer, hint_ru, hint_uz):
    b=section(key,ru,uz,code)
    b.update(kind='practice',correct_answer=str(answer),hint_ru=hint_ru,hint_uz=hint_uz)
    return b
