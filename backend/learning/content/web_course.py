"""Single ordered registry. Existing lessons 1/13 are reused, never regenerated."""
from .web.lesson13 import LESSON as L13
from .web.html_revision import HTML_LESSONS
from .web.lesson07 import LESSON as L07
from .web.lesson08 import LESSON as L08
from .web.lesson09 import LESSON as L09
from .web.lesson10 import LESSON as L10
from .web.lesson11 import LESSON as L11
from .web.lesson12 import LESSON as L12
from .web.lesson14 import LESSON as L14
from .web.lesson15 import LESSON as L15
from .web.lesson16 import LESSON as L16
from .web.css_pages import as_pages
LESSONS=[*HTML_LESSONS,*(as_pages(l) for l in (L07,L08,L09,L10,L11,L12,L13,L14,L15,L16))]
