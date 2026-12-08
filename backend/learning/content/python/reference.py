"""Reference coverage: every existing Python theory block containing code."""
import ast
import re
from copy import deepcopy
from learning.content.python_course import LESSONS
GROUPS={1:'basics',2:'numbers',3:'branches',4:'branches',5:'loops',6:'loops',7:'loops',8:'loops',9:'strings',10:'strings',11:'lists',12:'lists',13:'functions',14:'functions',15:'functions',16:'functions',17:'dicts',18:'sets',19:'args',20:'modules',21:'errors',22:'errors',23:'files'}

def syntax_title(block,number):
    """Use actual syntax instead of a teaching-story heading. Code stays unchanged."""
    labels={
        'first-print':'print()', 'sequence':('print() · порядок','print() · ketma-ketlik'),
        'quotes':"str · \"…\" · '…'", 'values':'int · str',
        'need-name':('= · переменные','= · o‘zgaruvchilar'), 'inspect-types':'type() · int · float · str · bool',
        'dynamic-type':('type() · переприсваивание','type() · qayta bog‘lash'),
        'update':('= · изменение значения','= · qiymatni o‘zgartirish'),
        'expression':('= · выражение','= · ifoda'), 'order':('= · порядок','= · ketma-ketlik'),
        'style':'snake_case · #', 'sep-end':'print() · sep · end',
        'quotient-remainder':'// · %', 'arithmetic':'+ · - · * · / · **',
        'precedence':('(…) · приоритет','(…) · ustuvorlik'),
    }
    if number<=2 and block['key'] in labels:return labels[block['key']]
    if block['config'].get('expected_error'):return block['config']['expected_error']
    try:tree=ast.parse(block['code'])
    except SyntaxError:return 'Python · SyntaxError'
    names=[]
    def add(name):
        if name not in names:names.append(name)
    # Preserve the example's main operation before incidental print/input calls.
    for node in ast.walk(tree):
        if isinstance(node,ast.For):
            add('for')
            if isinstance(node.iter,ast.Call) and isinstance(node.iter.func,ast.Name) and node.iter.func.id=='range':add(ast.unparse(node.iter))
        elif isinstance(node,ast.While):add('while')
        elif isinstance(node,ast.FunctionDef):add('def '+node.name+'()')
        elif isinstance(node,(ast.Import,ast.ImportFrom)):add('import' if isinstance(node,ast.Import) else 'from … import')
        elif isinstance(node,ast.Try):add('try · except')
        elif isinstance(node,ast.If) and not any(isinstance(n,(ast.FunctionDef,ast.For,ast.While)) for n in tree.body):add('if · else')
        elif isinstance(node,ast.With):add('with · open()')
        elif isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute):add(node.func.attr+'()')
        elif isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id in {'type','input','int','float','str','bool','len','list','tuple','dict','set','sum','min','max','sorted','abs','round'}:add(node.func.id+'()')
        elif isinstance(node,ast.Compare):
            for op in node.ops:add({ast.Eq:'==',ast.NotEq:'!=',ast.Lt:'<',ast.LtE:'<=',ast.Gt:'>',ast.GtE:'>=',ast.In:'in',ast.NotIn:'not in',ast.Is:'is',ast.IsNot:'is not'}.get(type(op),'сравнение / taqqoslash'))
        elif isinstance(node,ast.List):add('list')
        elif isinstance(node,ast.Tuple):add('tuple')
        elif isinstance(node,ast.Dict):add('dict')
        elif isinstance(node,ast.Set):add('set')
    if not names:
        for node in ast.walk(tree):
            if isinstance(node,ast.Call) and isinstance(node.func,ast.Name):add(node.func.id+'()')
    if not names:return ('= · переменные','= · o‘zgaruvchilar')
    return ' · '.join(names[:4])

ENTRIES=[]
for lesson in LESSONS:
    for original in lesson['blocks']:
        if original['kind']!='theory' or not original.get('code'):continue
        b=deepcopy(original)
        b['key']=f"{GROUPS[lesson['number']]}-{lesson['number']:02}-{b['key']}"
        b['config']={k:v for k,v in b['config'].items() if k in ('lesson_format','output','expected_error','stdin','files')}
        b['config']['lesson_slug']=lesson['slug'];b['visualization']='';b['correct_answer']=''
        title=syntax_title(original,lesson['number'])
        for lang in ('ru','uz'):
            # Retain the full source explanation inside, including its original heading.
            localized_title=title if isinstance(title,str) else title[0 if lang=='ru' else 1]
            b[lang]=localized_title+'\n'+original[lang]
            b['hint_'+lang]=original.get('hint_'+lang,'')
        ENTRIES.append(b)
