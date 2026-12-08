"""Declarative HTML/CSS metadata; no executable component source in the DB."""
import re
from django.core.exceptions import ValidationError
SLIDE_TYPES = {'concept','explanation','code','comparison','visualization','practice','guided-practice','summary'}
LABS = {'html-tree','semantic-map','flexbox','html-attribute','css-property','css-selector','viewport'}

def validate_config(config):
    if not isinstance(config,dict): raise ValidationError({'config':'Expected an object.'})
    if 'intro_scene' in config or 'intro_chapter' in config:
        from .content.web_intro import SCENES,CHAPTERS
        if not isinstance(config.get('intro_scene'),str) or config['intro_scene'] not in SCENES:
            raise ValidationError({'config':'Unknown introduction scene.'})
        if not isinstance(config.get('intro_chapter'),str) or config['intro_chapter'] not in CHAPTERS:
            raise ValidationError({'config':'Unknown introduction chapter.'})
    if 'slide_type' in config and (not isinstance(config['slide_type'],str) or config['slide_type'] not in SLIDE_TYPES):
        raise ValidationError({'config':'Unknown slide type.'})
    for field in ('css','comparison_html','comparison_css','starter_css','starter_html'):
        if field in config and (not isinstance(config[field],str) or len(config[field])>20000):
            raise ValidationError({'config':f'Invalid {field}.'})
    for field in ('added','comparison_added'):
        if field in config and (not isinstance(config[field],list) or len(config[field])>80 or any(not isinstance(x,int) or isinstance(x,bool) or not 1<=x<=200 for x in config[field])):
            raise ValidationError({'config':'Invalid added line numbers.'})
    if 'lab' in config and (not isinstance(config['lab'],str) or config['lab'] not in LABS):
        raise ValidationError({'config':'Unknown interactive model.'})
    if 'topics' in config and (not isinstance(config['topics'],list) or len(config['topics'])>10 or any(not isinstance(x,str) or not re.fullmatch(r'[a-z0-9-]{1,80}',x) for x in config['topics'])):
        raise ValidationError({'config':'Invalid topic IDs.'})

    if config.get('lab') in {'html-attribute','css-property','css-selector'}:
        control=config.get('control')
        if not isinstance(control,dict):raise ValidationError({'config':'A control descriptor is required.'})
        prop,values,selector=control.get('property'),control.get('values'),control.get('selector')
        allowed={'tag','start','width','type'} if config['lab']=='html-attribute' else {'selector'} if config['lab']=='css-selector' else {'color','background-color','font-size','padding','margin','border-radius','display','position','opacity','background-repeat','background-position','background-size','box-shadow','border','width','font-weight','font-style','text-align','text-transform','text-decoration','line-height','justify-content','align-items','flex-direction','flex-wrap','gap','transform'}
        if not isinstance(prop,str) or prop not in allowed:raise ValidationError({'config':'Unknown controlled property.'})
        if not isinstance(selector,str) or not re.fullmatch(r'[.#]?[a-zA-Z][a-zA-Z0-9_-]{0,40}',selector):raise ValidationError({'config':'Invalid demo selector.'})
        if not isinstance(values,list) or not 2<=len(values)<=8 or any(not isinstance(v,str) or not re.fullmatch(r'[.#a-zA-Z0-9_(),% -]{1,80}',v) for v in values):raise ValidationError({'config':'Invalid control values.'})
        if config['lab']=='html-attribute':
            valid={'tag':{'h1','h2','h3','h4','h5','h6'},'type':{'text','email','password','number'}}
            if prop in valid and any(v not in valid[prop] for v in values):raise ValidationError({'config':'Invalid HTML attribute value.'})
            if prop in {'width','start'} and any(not v.isdigit() or not 1<=int(v)<=1000 for v in values):raise ValidationError({'config':'Invalid numeric attribute.'})

def public_config(block):
    if block.content.subject.slug == 'django':
        from .django_content import public_config as django_config
        return django_config(block.config, block.content.kind)
    if block.visualization=='list-index': return {'items':block.config['items']}
    if block.content.subject.slug == 'python':
        from .python_content import public_config as python_config
        return python_config(block.config)
    if block.content.subject.slug == 'oop':
        from .oop_content import validate_config as validate_oop_config
        validate_oop_config(block.config)
        return {key:block.config[key] for key in ('output','steps','diagram','table','pdf_page','code_after','task_slug','expected_error','lesson_slug','oop_visual','practice_tab','tag','trace') if key in block.config}
    if block.content.subject.slug not in ('html','css','bulma'): return {}
    validate_config(block.config)
    return {key:block.config[key] for key in ('slide_type','css','comparison_html','comparison_css','starter_css','starter_html','lab','topics','control','intro_scene','intro_chapter','added','comparison_added') if key in block.config}
