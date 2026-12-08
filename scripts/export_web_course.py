"""Test bridge: structured local authoring fixtures, not frontend production data."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from learning.content.web_course import LESSONS
print(json.dumps(LESSONS,ensure_ascii=False))
