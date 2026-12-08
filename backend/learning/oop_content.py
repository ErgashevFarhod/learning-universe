"""Bounded, declarative OOP traces. No Python execution from API or database."""
from django.core.exceptions import ValidationError


def validate_config(config):
    def reject(message):
        raise ValidationError({'config': message})

    def text(value, limit):
        return isinstance(value, str) and 0 < len(value) <= limit

    if not isinstance(config, dict):
        reject('Expected an object.')
    if 'output' in config and (not isinstance(config['output'], str) or len(config['output']) > 20000):
        reject('Invalid expected output.')
    for key, values in {'diagram': {'objects','principles','blueprint','self'}, 'table': {'objects'}, 'expected_error': {'TypeError','AttributeError'}}.items():
        if key in config and (not isinstance(config[key],str) or config[key] not in values):
            reject('Unknown OOP visual descriptor.')
    if 'code_after' in config and (type(config['code_after']) is not int or not 0 <= config['code_after'] <= 20):
        reject('Invalid code placement.')
    if 'pdf_page' in config and (type(config['pdf_page']) is not int or not 6 <= config['pdf_page'] <= 77):
        reject('Invalid source page.')
    if 'task_slug' in config and config['task_slug'] not in ('oop-task-book','oop-task-phone','oop-lesson-41-tasks','oop-lesson-42-tasks','oop-lesson-43-tasks','oop-lesson-44-tasks','oop-lesson-45-tasks','oop-practice-01','oop-practice-02','oop-practice-03','oop-practice-04','oop-practice-05'):
        reject('Unknown linked task.')
    if 'lesson_slug' in config and config['lesson_slug'] not in ('oop-class-instance','oop-methods-state','oop-encapsulation-composition','oop-inheritance','oop-shop-project'):
        reject('Unknown linked lesson.')
    if 'oop_visual' in config and config['oop_visual'] not in {'objects','principles','class-object','vocab','init-steps','self','courier','class-attr','shared-list','method-self','return-print','str-toggle','has-is','price-guard','method-lookup','super-steps','poly-loop','classes-map','cart'}:
        reject('Unknown OOP visual.')
    if 'tag' in config and not text(config['tag'], 60):
        reject('Invalid reference tag.')
    if 'trace' in config:
        steps = config['trace']
        if not isinstance(steps, list) or not 1 <= len(steps) <= 8 or not all(
                isinstance(st, dict) and set(st) == {'call', 'target', 'ru', 'uz'} and text(st['ru'], 300) and text(st['uz'], 300)
                and all(isinstance(lines, list) and all(type(n) is int and 1 <= n <= 60 for n in lines) for lines in (st['call'], st['target']))
                for st in steps):
            reject('Invalid reference trace.')
    if 'practice_tab' in config and config['practice_tab'] is not True:
        reject('practice_tab must be true.')
    if 'steps' not in config:
        return
    steps = config['steps']
    if not isinstance(steps, list) or not 2 <= len(steps) <= 12:
        reject('Provide 2–12 trace steps.')
    for step in steps:
        if not isinstance(step, dict):
            reject('Invalid trace step.')
        for field in ('label_ru', 'label_uz', 'detail_ru', 'detail_uz'):
            if not text(step.get(field), 1500):
                reject('Every trace step requires RU/UZ labels and explanations.')
        objects = step.get('objects')
        if not isinstance(objects, list) or not 1 <= len(objects) <= 8:
            reject('Provide 1–8 objects per step.')
        for obj in objects:
            if not isinstance(obj, dict) or not text(obj.get('name'), 100):
                reject('Invalid object name.')
            fields = obj.get('fields')
            if not isinstance(fields, dict) or not 1 <= len(fields) <= 12:
                reject('Provide 1–12 object fields.')
            if any(not text(key, 100) or not text(value, 500) for key, value in fields.items()):
                reject('Object fields must contain bounded strings.')
