"""Only completed Python lessons are registered. No placeholder records."""
from .python.lesson01 import LESSON as FIRST
from .python.lesson02 import LESSON as SECOND
from .python.lesson03 import LESSON as THIRD
from .python.lesson04 import LESSON as FOURTH
from .python.lesson05 import LESSON as FIFTH
from .python.lesson06 import LESSON as SIXTH
from .python.lesson07 import LESSON as SEVENTH
from .python.lesson08 import LESSON as EIGHTH
from .python.lesson09 import LESSON as NINTH
from .python.lesson10 import LESSON as TENTH
from .python.lesson11 import LESSON as ELEVENTH
from .python.lesson12 import LESSON as TWELFTH
from .python.lesson13 import LESSON as THIRTEENTH
from .python.lesson14 import LESSON as FOURTEENTH
from .python.lesson15 import LESSON as FIFTEENTH
from .python.lesson16 import LESSON as SIXTEENTH
from .python.lesson17 import LESSON as SEVENTEENTH
from .python.lesson18 import LESSON as EIGHTEENTH
from .python.lesson19 import LESSON as NINETEENTH
from .python.lesson20 import LESSON as TWENTIETH
from .python.lesson21 import LESSON as TWENTY_FIRST
from .python.lesson22 import LESSON as TWENTY_SECOND
from .python.lesson23 import LESSON as TWENTY_THIRD
LESSONS=[FIRST,SECOND,THIRD,FOURTH,FIFTH,SIXTH,SEVENTH,EIGHTH,NINTH,TENTH,ELEVENTH,TWELFTH,THIRTEENTH,FOURTEENTH,FIFTEENTH,SIXTEENTH,SEVENTEENTH,EIGHTEENTH,NINETEENTH,TWENTIETH,TWENTY_FIRST,TWENTY_SECOND,TWENTY_THIRD]

# Additive classroom refinements: preserve the authored sequence and every old key.
from .python.details import apply_details
apply_details(LESSONS)
